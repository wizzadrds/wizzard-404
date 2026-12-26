#!/usr/bin/env python3
"""Orquestador determinista de Wizzard 404.

Los LLM proponen texto; Python decide si un artefacto es válido. El pipeline
mantiene el modo --dry-run y deja el resultado para aprobación humana.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from scoring import score_idea, select_winner
from entities import build as build_entities
from continuity import check as continuity_check, fingerprint
from lexicon import check_terms, validate_title
from guard import assert_complete
from monster_designer import design_prompt, dry_design, validate_monster_design, validate_script_uses_design
from validators import HardFail, count_words, validate_beat_sheet, validate_idea, validate_script, validate_production
from qa_deterministic import run_qa
from versions import save_version

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "runs"
DB_PATH = ROOT / "data" / "wizzard404.sqlite3"

SYSTEM = """Eres un agente de Wizzard 404, canal de Shorts de terror psicológico y misterio en Roblox.
La fórmula es objeto cotidiano + costumbre del pueblo + una única regla rompible + un monstruo
original. El avatar lleva gorro azul oscuro, sudadera gris, pantalón negro y zapatillas blancas.
No uses magia épica, leyendas famosas, gore, armas, sangre, violencia gráfica, deformación corporal, asfixia, inventario, servidores, chat, Robux, cuentas, expulsiones ni otros creadores.
Devuelve únicamente el JSON solicitado, sin Markdown ni explicaciones."""


@dataclass
class LLMClient:
    base_url: str
    api_key: str
    model: str
    provider: str = "openai"

    def ask(self, system: str, user: str) -> str:
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        if self.provider == "ollama":
            url = self.base_url.rstrip("/") + "/api/chat"
            payload = {"model": self.model, "stream": False, "messages": messages,
                       "options": {"temperature": 0.8}}
        else:
            url = self.base_url.rstrip("/") + "/chat/completions"
            payload = {"model": self.model, "temperature": 0.8, "messages": messages}
        request = Request(url, data=json.dumps(payload).encode(), method="POST", headers={
            "Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}",
        })
        for attempt in range(3):
            try:
                with urlopen(request, timeout=90) as response:
                    data = json.loads(response.read().decode())
                return data["message"]["content"] if self.provider == "ollama" else data["choices"][0]["message"]["content"]
            except HTTPError as exc:
                detail = exc.read().decode(errors="replace")
                if exc.code in (429, 500, 502, 503, 504) and attempt < 2:
                    time.sleep(2 ** attempt)
                    continue
                raise RuntimeError(f"API HTTP {exc.code} en {url}: {detail}") from exc
            except URLError as exc:
                if attempt < 2:
                    time.sleep(2 ** attempt)
                    continue
                raise RuntimeError(f"No se pudo conectar con {url}: {exc.reason}") from exc
        raise RuntimeError("La API no respondió tras tres intentos")


class Memory:
    def __init__(self, path: Path = DB_PATH):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path)
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS runs (
            id TEXT PRIMARY KEY, created_at TEXT NOT NULL, brief TEXT NOT NULL, status TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS ideas (
            id TEXT PRIMARY KEY, run_id TEXT NOT NULL, premise TEXT NOT NULL, family TEXT,
            status TEXT NOT NULL, payload TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS artifacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT, run_id TEXT NOT NULL,
            stage TEXT NOT NULL, payload TEXT NOT NULL
        );
        """)
        self.db.commit()

    def run(self, run_id: str, brief: dict[str, Any]) -> None:
        self.db.execute("INSERT INTO runs VALUES (?, ?, ?, ?)",
                        (run_id, datetime.now(timezone.utc).isoformat(),
                         json.dumps(brief, ensure_ascii=False), "running"))
        self.db.commit()

    def idea(self, run_id: str, payload: dict[str, Any], status: str) -> None:
        idea_id = payload.get("id") or str(uuid.uuid4())
        try:
            self.db.execute("INSERT INTO ideas VALUES (?, ?, ?, ?, ?, ?)", (
                idea_id, run_id, payload.get("title", payload.get("premise", "")),
                payload.get("family"), status, json.dumps(payload, ensure_ascii=False)))
        except sqlite3.IntegrityError:
            idea_id = f"{idea_id}-{uuid.uuid4().hex[:8]}"
            payload["id"] = idea_id
            self.db.execute("INSERT INTO ideas VALUES (?, ?, ?, ?, ?, ?)", (
                idea_id, run_id, payload.get("title", payload.get("premise", "")),
                payload.get("family"), status, json.dumps(payload, ensure_ascii=False)))
        self.db.commit()

    def artifact(self, run_id: str, stage: str, payload: Any) -> None:
        self.db.execute("INSERT INTO artifacts(run_id, stage, payload) VALUES (?, ?, ?)",
                        (run_id, stage, json.dumps(payload, ensure_ascii=False)))
        self.db.commit()

    def finish(self, run_id: str, status: str) -> None:
        self.db.execute("UPDATE runs SET status = ? WHERE id = ?", (status, run_id))
        self.db.commit()


def parse_json(text: str) -> Any:
    starts = [pos for pos in (text.find("{"), text.find("[")) if pos >= 0]
    if not starts:
        raise ValueError("El agente no devolvió JSON")
    decoder = json.JSONDecoder()
    value, _ = decoder.raw_decode(text[min(starts):].lstrip())
    return value


def ask(client: LLMClient | None, prompt: str, dry: bool) -> Any:
    if dry:
        raise RuntimeError("ask() no se usa directamente en dry-run")
    return parse_json(client.ask(SYSTEM, prompt))


def dry_idea(index: int, brief: dict[str, Any]) -> dict[str, Any]:
    objects = ["cesta de mimbre", "reloj de pared", "llave oxidada", "tinaco", "perro callejero"]
    return {
        "id": f"dry-{index}-{uuid.uuid4().hex[:8]}", "title": f"La regla de la {objects[index - 1]}",
        "object": objects[index - 1], "object_role": "mechanism", "era": "actual", "custom": "en mi pueblo nadie deja el objeto mirando a la puerta",
        "rule": f"Si dejas {objects[index - 1]} mirando a la puerta, no vuelvas a mirarlo hasta salir de la tienda",
        "monster": {"name": f"El Vigía {index}", "behavior": "aparece solo en el reflejo", "voice_line": None},
        "location": (brief.get("allowed_locations") or ["la tienda del mapa fijo"])[0],
        "visual_clue": "el objeto cambia de orientación cuando Wizzard mira a cámara",
        "consequence": "cada vez que se rompe la regla, una silueta ocupa un lugar más cercano",
        "family": f"dry-{index}", "production_note": "se puede construir con piezas básicas de Roblox",
    }


def fixed_beat_sheet(winner: dict[str, Any], design: dict[str, Any]) -> dict[str, Any]:
    obj = winner["object"]
    location = winner["location"]
    rule = winner["rule"]
    monster = winner["monster"]["name"]
    clue = winner["visual_clue"]
    consequence = winner["consequence"]
    signature = design["signature_movement"]
    parts = ", ".join(part["name"] for part in design["body_parts"][:2])
    scenes = [
        (0, 5, "Hook", True, f"El avatar entra en {location}; aparece {obj}.", "", "¿Qué ocurre?"),
        (5, 15, "Costumbre y regla", False, f"Se muestra la costumbre. Regla resumida: {rule.split(",")[0]}.", "", "Regla del pueblo"),
        (15, 28, "Ruptura y pista", True, f"{clue} El avatar rompe la regla; se mueve {signature}.", "", "NO LO HAGAS"),
        (28, 40, "Consecuencia y loop", False, f"{monster} revela {parts}; {signature}. Consecuencia: {consequence}", "", "¿Lo harías?"),
    ]
    return {"duration_seconds": 40, "scenes": [
        {"start": start, "end": end, "name": name, "clue": has_clue,
         "visual": visual, "voiceover": voiceover, "sound": "ambiente de tensión",
         "text": text}
        for start, end, name, has_clue, visual, voiceover, text in scenes
    ]}


def dry_script(winner: dict[str, Any], design: dict[str, Any]) -> dict[str, Any]:
    text = ("En mi pueblo hay una regla para la tienda: nunca dejes la cesta mirando a la puerta. "
            "Yo pensé que era una costumbre absurda, hasta que la cesta cambió de sitio mientras hablaba. "
            "Primero apareció detrás del mostrador. Después estaba junto a la entrada. La tercera vez que la miré, se inclina contra la gravedad. "
            "El reflejo mostró una silueta que no estaba allí. Rompí la regla para comprobarlo y todas las luces "
            "se apagaron. Salí caminando, pero escuché la cesta arrastrándose detrás de mí. En el último plano "
            "seguía dentro de la tienda, mirando a la puerta. ¿Tú habrías vuelto a mirar?")
    return {"title": winner["title"], "duration_seconds": 40, "word_count": 100,
            "monster": winner["monster"]["name"], "script": text,
            "on_screen_text": ["NO LA MIRES"], "cta": "¿Tú habrías vuelto a mirar?"}


def guard_prompt(script: dict[str, Any], winner: dict[str, Any], entities: list[dict[str, str]]) -> str:
    return f"""Compara el guion con la idea y devuelve SOLO JSON. Debes incluir exactamente estos nueve checks:
{{"checks":[{{"name":"logic","passed":true}},{{"name":"entities","passed":true}},{{"name":"title","passed":true}},{{"name":"terms","passed":true}},{{"name":"clarity","passed":true}},{{"name":"terror","passed":true}},{{"name":"retention","passed":true}},{{"name":"canon","passed":true}},{{"name":"visual","passed":true}}],"issues":[]}}
Si algún check es false, añade issue con criterion, quote, severity y fix. No devuelvas issues=[] si hay un check false.
IDEA: {json.dumps(winner, ensure_ascii=False)}
ENTIDADES: {json.dumps(entities, ensure_ascii=False)}
GUION: {json.dumps(script, ensure_ascii=False)}"""


def critique_prompt(script: dict[str, Any], winner: dict[str, Any]) -> str:
    return f"""Devuelve un objeto JSON con esta forma exacta:
{{"issues":[{{"id":"I1","severity":"blocking|minor","quote":"texto exacto","fix":"corrección concreta"}}]}}
Analiza lógica, claridad, terror, ritmo y coherencia Roblox. Comprueba también que cada elemento del guion procede de la idea ganadora y que no introduce conceptos sin relación. Si todo está bien devuelve issues=[].
IDEA GANADORA: {json.dumps(winner, ensure_ascii=False)}
GUION: {json.dumps(script, ensure_ascii=False)}"""


def rewrite_prompt(script: dict[str, Any], critique: dict[str, Any], winner: dict[str, Any]) -> str:
    return f"""Corrige el guion sin cambiar el monstruo, objeto, localización ni regla ganadora.
Devuelve exactamente:
{{"fixes":[{{"issue_id":"I1","applied":true,"how":"qué cambió"}}],"script":{{"title":"...","duration_seconds":40,"word_count":0,"monster":"...","script":"95-105 palabras","on_screen_text":["máximo cinco palabras"],"cta":"..."}}}}
Cada issue blocking debe aparecer en fixes con applied=true.
IDEA: {json.dumps(winner, ensure_ascii=False)}
GUION: {json.dumps(script, ensure_ascii=False)}
CRÍTICA: {json.dumps(critique, ensure_ascii=False)}"""


def production_prompt(script: dict[str, Any], winner: dict[str, Any], beat_sheet: dict[str, Any], design: dict[str, Any]) -> str:
    return f"""Crea producción para ESTE guion y ESTA ficha visual, sin inventar monstruos, reglas, objetos o conceptos. Incluye design_refs con nombres de partes del diseño cuando el monstruo sea visible. Sin sangre, mutilación ni daño corporal. Cada visual debe ser una frase breve y grabable, sin copiar el guion completo. Cada texto en pantalla debe tener como máximo 5 palabras. No pongas el CTA dentro de storyboard.text; devuélvelo en un campo separado llamado cta. Devuelve:
{{"storyboard":[{{"scene":1,"camera":"...","visual":"...","sound":"...","text":"máximo cinco palabras"}}],
"roblox_tasks":["..."],"audio_notes":"...","cta":"máximo cinco palabras"}}
IDEA: {json.dumps(winner, ensure_ascii=False)}
BEAT SHEET: {json.dumps(beat_sheet, ensure_ascii=False)}
DISEÑO VISUAL: {json.dumps(design, ensure_ascii=False)}
GUION: {json.dumps(script, ensure_ascii=False)}"""


def run_pipeline(brief: dict[str, Any], client: LLMClient | None, dry: bool) -> Path:
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:6]
    out = RUNS / run_id
    out.mkdir(parents=True, exist_ok=True)
    memory = Memory()
    memory.run(run_id, brief)
    recent_families: list[str] = []
    previous_continuity: list[dict[str, str]] = []
    allowed_terms = brief.get("allowed_terms", [])

    bundles = {
        "costumbre_rota": "Propón UNA idea basada en una costumbre social rota.",
        "señal_muda": "Propón UNA idea donde una señal visual o sonora avisa del monstruo.",
        "objeto_incorrecto": "Propón UNA idea donde un objeto cotidiano se usa de forma incorrecta.",
        "regla_horaria": "Propón UNA idea basada en una hora o rutina del pueblo.",
        "mutador": "Propón UNA idea original sin copiar premisas previas.",
    }
    ideas: list[dict[str, Any]] = []
    rejected: list[dict[str, str]] = []

    def generate(index: int, source: str, instruction: str) -> tuple[str, Any]:
        prompt = f"""Devuelve EXACTAMENTE UN objeto JSON, nunca una lista:
{{"id":"...","title":"...","object":"un solo objeto","object_role":"mechanism","custom":"...","rule":"una sola regla condicional",
"monster":{{"name":"...","behavior":"...","voice_line":null}},"location":"un lugar coherente del pueblo","era":"una época coherente",
"visual_clue":"...","consequence":"...","family":"...","production_note":"..."}}
{instruction}
El objeto debe ser el mecanismo: la regla debe nombrarlo o interactuar con él y contener una acción concreta. Inventa cualquier localización que tenga sentido dentro del pueblo y de la época; los ejemplos del brief no son una lista cerrada. La historia es cinematográfica, no un juego: no uses inventario, servidor, chat, Robux, cuentas, expulsiones ni misiones. No uses referencias como "algo", "cosas" o "el primer objeto".
Brief: {json.dumps(brief, ensure_ascii=False)}"""
        return source, (dry_idea(index, brief) if dry else ask(client, prompt, False))

    def register_candidate(value: dict[str, Any], source: str) -> None:
        value["created_by"] = source
        validate_idea(value, brief, recent_families)
        term_errors = check_terms(json.dumps(value, ensure_ascii=False), allowed_terms)
        term_errors.extend(validate_title(value["title"], value, allowed_terms))
        if term_errors:
            raise HardFail("; ".join(sorted(set(term_errors))))
        continuity_errors = continuity_check(value, previous_continuity)
        if continuity_errors:
            raise HardFail("; ".join(continuity_errors))
        value["continuity"] = fingerprint(value)
        value["score"] = score_idea(value)
        ideas.append(value)
        memory.idea(run_id, value, "candidate")

    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(generate, index, source, instruction)
                for index, (source, instruction) in enumerate(bundles.items(), start=1)]
        for job in as_completed(jobs):
            source, value = job.result()
            if isinstance(value, list):
                rejected.append({"source": source, "reason": "devolvió una lista, no una idea"})
                continue
            try:
                register_candidate(value, source)
            except (HardFail, KeyError, TypeError) as exc:
                if dry:
                    rejected.append({"source": source, "reason": str(exc)})
                    continue
                try:
                    repaired = ask(client, f"""Corrige esta idea y devuelve un único objeto JSON.
El validador la rechazó por: {exc}
El objeto debe ser el mecanismo de la regla, la regla debe mencionar el objeto y una acción concreta.
No uses Robux, Bloxburg ni referencias ambiguas. Mantén la tienda del mapa fijo.
IDEA ORIGINAL: {json.dumps(value, ensure_ascii=False)}""", False)
                    if isinstance(repaired, list):
                        raise HardFail("la reparación devolvió una lista")
                    register_candidate(repaired, source)
                except (HardFail, KeyError, TypeError) as repair_exc:
                    rejected.append({"source": source, "reason": f"{exc}; reparación: {repair_exc}"})

    memory.artifact(run_id, "generator_rejections", rejected)
    memory.artifact(run_id, "valid_ideas", ideas)
    if len(ideas) < 3:
        memory.finish(run_id, "rejected")
        raise RuntimeError(f"Solo quedaron {len(ideas)} ideas válidas; se necesitan al menos 3. Rechazos: {rejected}")

    winner = select_winner(ideas)
    memory.artifact(run_id, "winner", winner)
    entities = build_entities(winner)
    memory.artifact(run_id, "entities", entities)
    monster_design = dry_design(winner) if dry else ask(client, design_prompt(winner), False)
    try:
        validate_monster_design(monster_design, winner)
    except HardFail as exc:
        if dry:
            raise
        last_design_error = exc
        for design_attempt in range(3):
            monster_design = ask(client, f"""Rediseña este monstruo manteniendo EXACTAMENTE el objeto y la idea. Corrige este error: {last_design_error}. Debe tener al menos tres partes corporales, dos rasgos de silueta, movimiento, sonido y efecto ambiental. No uses sangre, gore, mutilación, asfixia, piel, extremidades, deformación ni daño corporal. Devuelve únicamente la ficha JSON completa.
NOMBRE OBLIGATORIO: {winner["monster"]["name"]}
OBJETO OBLIGATORIO: {winner["object"]}
IDEA: {json.dumps(winner, ensure_ascii=False)}
DISEÑO FALLIDO: {json.dumps(monster_design, ensure_ascii=False)}""", False)
            monster_design["body_source"] = winner["object"]
            try:
                validate_monster_design(monster_design, winner)
                break
            except HardFail as repair_error:
                last_design_error = repair_error
        else:
            raise last_design_error
    memory.artifact(run_id, "monster_design", monster_design)
    beat_sheet = fixed_beat_sheet(winner, monster_design)
    validate_beat_sheet(beat_sheet)
    memory.artifact(run_id, "beat_sheet", beat_sheet)

    script = dry_script(winner, monster_design) if dry else ask(client, f"""Escribe un único guion de 95-105 palabras para esta idea.
No introduzcas otros monstruos, objetos, reglas ni localizaciones. Usa un título de máximo 8 palabras. Evita "borrado para siempre", mutilación y daño corporal; utiliza una consecuencia inquietante pero psicológica. Devuelve JSON:
{{"title":"...","duration_seconds":40,"word_count":0,"monster":"{winner['monster']['name']}","script":"...","on_screen_text":["máximo cinco palabras"],"cta":"..."}}
IDEA: {json.dumps(winner, ensure_ascii=False)}
DISEÑO VISUAL: {json.dumps(monster_design, ensure_ascii=False)}
El guion debe mencionar el movimiento distintivo del diseño sin añadir violencia.
""", False)
    try:
        validate_script(script, winner, [idea["monster"]["name"] for idea in ideas])
        validate_script_uses_design(script, monster_design)
    except HardFail as exc:
        if dry:
            raise
        last_error = exc
        for attempt in range(4):
            current_words = count_words(script.get("script", ""))
            needed = 100 - current_words
            script = ask(client, f"""Expande este guion sin cambiar monstruo, objeto, regla, localización ni título. Añade aproximadamente {needed} palabras naturales y conserva el tono. Debe quedar entre 95 y 105 palabras reales. Error anterior: {last_error}.
Devuelve solo JSON:
{{"title":"...","duration_seconds":40,"word_count":0,"monster":"{winner["monster"]["name"]}","script":"...","on_screen_text":["máximo cinco palabras"],"cta":"..."}}
GUION ANTERIOR: {json.dumps(script, ensure_ascii=False)}""", False)
            try:
                validate_script(script, winner, [idea["monster"]["name"] for idea in ideas])
                validate_script_uses_design(script, monster_design)
                break
            except HardFail as retry_error:
                last_error = retry_error
        else:
            raise last_error
    version = save_version(winner["id"], script["script"], None, "draft")
    memory.artifact(run_id, "script_v1", {"version": version, **script})

    script["word_count"] = count_words(script["script"])
    guard_result = {"checks": [{"name": name, "passed": True} for name in ("logic", "entities", "title", "terms", "clarity", "terror", "retention", "canon", "visual")], "issues": []} if dry else ask(client, guard_prompt(script, winner, entities), False)
    assert_complete(guard_result)
    memory.artifact(run_id, "semantic_guard", guard_result)
    critique = {"issues": []} if dry else ask(client, critique_prompt(script, winner), False)
    if not isinstance(critique, dict) or not isinstance(critique.get("issues", []), list):
        critique = {"issues": [{"id": "FORMAT", "severity": "blocking", "quote": "",
                               "fix": "La crítica no respetó el formato JSON"}]}
    memory.artifact(run_id, "critique_v1", critique)
    rewrite = {"fixes": [], "script": script} if dry else ask(client, rewrite_prompt(script, critique, winner), False)
    if not isinstance(rewrite, dict):
        rewrite = {"fixes": [], "script": {}}
    rewritten = rewrite.get("script", {})
    if not rewritten:
        rewritten = script
    try:
        validate_script(rewritten, winner, [idea["monster"]["name"] for idea in ideas])
    except HardFail:
        rewritten = script
    if not dry:
        blocking = {issue.get("id") for issue in critique.get("issues", [])
                    if issue.get("severity") == "blocking"}
        covered = {fix.get("issue_id") for fix in rewrite.get("fixes", [])
                   if fix.get("applied")}
        if blocking - covered:
            raise RuntimeError(f"Reescritura incompleta: {sorted(blocking - covered)}")
    if rewritten["script"] != script["script"]:
        version = save_version(winner["id"], rewritten["script"], version, "fix:blocking")
    script = rewritten
    script["word_count"] = count_words(script["script"])
    memory.artifact(run_id, "script_final", {"version": version, **script})

    production = ({"storyboard": [{"scene": index, "camera": "vertical 9:16", "visual": scene["visual"], "sound": "ambiente", "text": scene["text"], "design_refs": ["cuerpo_del_objeto"]} for index, scene in enumerate(beat_sheet["scenes"], start=1)],
                   "roblox_tasks": monster_design["roblox_build_plan"], "audio_notes": "Ambiente sin música con letra.", "cta": script.get("cta", "")}
                  if dry else ask(client, production_prompt(script, winner, beat_sheet, monster_design), False))
    try:
        validate_production(production, expected_scenes=len(beat_sheet["scenes"]))
    except HardFail as exc:
        memory.artifact(run_id, "production_rejection", {"error": str(exc), "production": production})
        memory.finish(run_id, "rejected")
        raise RuntimeError(f"Producción rechazada: {exc}") from exc
    memory.artifact(run_id, "production", production)
    qa = run_qa(script, beat_sheet, winner, brief, production)
    if not qa["passed"]:
        memory.artifact(run_id, "qa", qa)
        memory.finish(run_id, "rejected")
        result = {"run_id": run_id, "status": "rejected", "winner": winner, "qa": qa}
        (out / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        raise RuntimeError(f"QA rechazó el Short: {qa['failures']}")

    memory.artifact(run_id, "qa", qa)
    memory.finish(run_id, "pending_review")
    result = {"run_id": run_id, "status": "pending_review", "brief": brief,
              "winner": winner, "entities": entities, "monster_design": monster_design, "beat_sheet": beat_sheet, "script": script,
              "critique": critique, "production": production, "qa": qa,
              "rejected_generators": rejected}
    (out / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief", required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    brief = json.loads(Path(args.brief).read_text(encoding="utf-8"))
    client = None if args.dry_run else LLMClient(
        os.environ.get("LLM_BASE_URL", "https://api.venice.ai/api/v1"),
        os.environ.get("LLM_API_KEY", os.environ.get("VENICE_API_KEY", "")),
        os.environ.get("LLM_MODEL", "default"),
        os.environ.get("LLM_PROVIDER", "openai"))
    print(run_pipeline(brief, client, args.dry_run))


if __name__ == "__main__":
    main()
