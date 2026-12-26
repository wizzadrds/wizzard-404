#!/usr/bin/env python3
"""MVP del orquestador multiagente de Wizzard 404.

Funciona en dry-run sin credenciales y con cualquier endpoint compatible con
OpenAI Chat Completions cuando se configuran LLM_BASE_URL, LLM_API_KEY y LLM_MODEL.
"""

from __future__ import annotations

import argparse
import json
import os
import sqlite3
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "runs"
DB_PATH = ROOT / "data" / "wizzard404.sqlite3"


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
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        })
        try:
            with urlopen(request, timeout=120) as response:
                data = json.loads(response.read().decode())
        except HTTPError as exc:
            detail = exc.read().decode(errors="replace")
            raise RuntimeError(f"API HTTP {exc.code} en {url}: {detail}") from exc
        except URLError as exc:
            raise RuntimeError(f"No se pudo conectar con {url}: {exc.reason}") from exc
        return data["message"]["content"] if self.provider == "ollama" else data["choices"][0]["message"]["content"]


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

    def run(self, run_id: str, brief: dict[str, Any]):
        self.db.execute("INSERT INTO runs VALUES (?, ?, ?, ?)",
                        (run_id, datetime.now(timezone.utc).isoformat(), json.dumps(brief), "running"))
        self.db.commit()

    def idea(self, run_id: str, payload: dict[str, Any], status: str):
        self.db.execute("INSERT INTO ideas VALUES (?, ?, ?, ?, ?, ?)", (
            payload.get("id", str(uuid.uuid4())), run_id, payload.get("premise", ""),
            payload.get("family"), status, json.dumps(payload, ensure_ascii=False)))
        self.db.commit()

    def artifact(self, run_id: str, stage: str, payload: Any):
        self.db.execute("INSERT INTO artifacts(run_id, stage, payload) VALUES (?, ?, ?)",
                        (run_id, stage, json.dumps(payload, ensure_ascii=False)))
        self.db.commit()

    def finish(self, run_id: str, status: str):
        self.db.execute("UPDATE runs SET status = ? WHERE id = ?", (status, run_id))
        self.db.commit()


SYSTEM = """Eres un agente del canal Wizzard 404. El canal crea Shorts de monstruos y misterio en Roblox.
El monstruo nace de objeto cotidiano + costumbre del pueblo + regla rompible. No uses magia épica,
leyendas famosas, gore, datos reales identificables ni nombres de otros creadores. El personaje lleva
gorro azul, sudadera gris, pantalón negro y zapatillas blancas. Devuelve JSON válido cuando se solicite."""

GENERATOR_PROMPTS = {
    "costumbre_rota": "Genera 4 ideas desde un objeto universal y una costumbre social del pueblo. Incluye familia de regla.",
    "costumbre_muda": "Genera 4 ideas donde una señal visual o sonora cotidiana avisa de un monstruo. Incluye familia de regla.",
    "mutador": "Genera 4 ideas nuevas usando patrones ganadores previos sin copiar premisas, nombres ni criaturas. Incluye familia.",
}


def parse_json(text: str) -> Any:
    start = min([x for x in (text.find("{"), text.find("[")) if x >= 0], default=-1)
    if start < 0:
        raise ValueError("El agente no devolvió JSON")
    # Gemini puede envolver el JSON en Markdown o añadir una explicación
    # después. raw_decode lee exactamente el primer valor completo y evita
    # el error "Extra data" sin aceptar JSON truncado.
    decoder = json.JSONDecoder()
    value, _end = decoder.raw_decode(text[start:].lstrip())
    return value


def ask(client: LLMClient | None, prompt: str, dry: bool) -> Any:
    if dry:
        return [{"id": str(uuid.uuid4()), "premise": f"Simulación: {prompt}", "family": "conteo"}]
    return parse_json(client.ask(SYSTEM, prompt))


def run_pipeline(brief: dict[str, Any], client: LLMClient | None, dry: bool) -> Path:
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:6]
    out = RUNS / run_id
    out.mkdir(parents=True, exist_ok=True)
    memory = Memory()
    memory.run(run_id, brief)

    candidates: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(ask, client, f"Brief: {json.dumps(brief)}\\n{prompt}", dry): name
                for name, prompt in GENERATOR_PROMPTS.items()}
        for job in as_completed(jobs):
            source = jobs[job]
            result = job.result()
            items = result if isinstance(result, list) else [result]
            for item in items:
                item["created_by"] = source
                candidates.append(item)
                memory.idea(run_id, item, "candidate")

    memory.artifact(run_id, "generators", candidates)
    shortlist = candidates[:4]
    memory.artifact(run_id, "tier0", shortlist)
    if not shortlist:
        memory.finish(run_id, "empty")
        raise RuntimeError("No quedaron candidatos")

    winner = shortlist[0]
    memory.artifact(run_id, "winner", winner)
    stages = {
        "beat_sheet": ask(client, f"Crea beat sheet para esta idea: {json.dumps(winner)}", dry),
        "script": ask(client, f"Escribe un guion de 90-110 palabras con tres hooks: {json.dumps(winner)}", dry),
        "critique": ask(client, f"Critica lógica, aburrimiento y previsibilidad: {json.dumps(winner)}", dry),
        "production": ask(client, f"Crea storyboard, sonido, texto y tareas de Roblox: {json.dumps(winner)}", dry),
        "qa": ask(client, f"Devuelve checklist QA binaria para este Short: {json.dumps(winner)}", dry),
    }
    for stage, payload in stages.items():
        memory.artifact(run_id, stage, payload)
    memory.finish(run_id, "ready_for_human")
    result = {"run_id": run_id, "brief": brief, "winner": winner, "stages": stages}
    (out / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief", required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    brief = json.loads(Path(args.brief).read_text())
    client = None if args.dry_run else LLMClient(
        os.environ.get("LLM_BASE_URL", "https://api.venice.ai/api/v1"),
        os.environ.get("LLM_API_KEY", os.environ.get("VENICE_API_KEY", "")),
        os.environ.get("LLM_MODEL", "default"),
        os.environ.get("LLM_PROVIDER", "openai"))
    print(run_pipeline(brief, client, args.dry_run))


if __name__ == "__main__":
    main()
