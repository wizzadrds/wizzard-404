"""Validaciones deterministas de Wizzard 404.

Estas comprobaciones no se delegan al modelo: contar palabras, escenas y elementos
es aritmética y debe producir un rechazo reproducible.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Any

GORE = re.compile(r"\b(sangre|gore|herida|víscera|viscera|tripas|desmembr|piel|dedos|arranca|mutil|extremidad|asfix|aplanan|deform)\w*\b", re.I)
EPIC = re.compile(r"\b(magia|hechizo|portal dimensional|dios|titán|titan|dragón|dragon|profecía|profecia)\b", re.I)
LEGENDS = re.compile(r"\b(llorona|chupacabra|duende|sombrerón|sombreron|sirena|basilisco)\b", re.I)
CREATORS = re.compile(r"\b(gelo|hello|gneff|jelo|custerk)\b", re.I)
SHARP = re.compile(r"\b(afilad|cuchilla|púa|pua|espina|garra|colmillo)\b", re.I)
CONDITION = re.compile(r"\b(si|cuando|antes de|después de|despues de|nunca|jamás|jamas|hasta que|mientras)\b", re.I)


class HardFail(ValueError):
    """El artefacto no puede pasar a la siguiente etapa."""


def norm(value: Any) -> str:
    text = unicodedata.normalize("NFD", str(value or "").lower())
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn")


def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", text or ""))


def text_of(value: Any) -> str:
    if isinstance(value, dict):
        return " ".join(text_of(v) for v in value.values())
    if isinstance(value, list):
        return " ".join(text_of(v) for v in value)
    return str(value or "")


def assert_single(label: str, value: str) -> None:
    value = str(value or "").strip()
    if not value:
        raise HardFail(f"{label} vacío")
    if "," in value or " / " in value or re.search(r"\s+y\s+", norm(value)):
        raise HardFail(f"{label} contiene varios elementos: {value!r}")


def validate_idea(idea: dict[str, Any], brief: dict[str, Any], recent_families: list[str] | None = None) -> None:
    if not isinstance(idea, dict):
        raise HardFail("la idea no es un objeto JSON")
    required = ("id", "title", "object", "object_role", "custom", "rule", "monster", "location", "era", "consequence", "family")
    missing = [key for key in required if not idea.get(key)]
    if missing:
        raise HardFail(f"faltan campos: {', '.join(missing)}")
    monster = idea["monster"] if isinstance(idea["monster"], dict) else {"name": str(idea["monster"])}
    for label, value in (("object", idea["object"]), ("location", idea["location"]),
                         ("monster.name", monster.get("name"))):
        assert_single(label, value)
    if not str(idea["rule"]).strip():
        raise HardFail("rule vacío")
    required_location = norm(brief.get("required_location", ""))
    allowed_locations = [norm(item) for item in brief.get("allowed_locations", [])]
    if required_location and required_location not in norm(idea["location"]):
        raise HardFail("la localización no coincide con el brief")
    if allowed_locations and norm(idea["location"]) not in allowed_locations:
        raise HardFail("la localización no pertenece al pueblo")
    allowed_eras = [norm(item) for item in brief.get("eras", [])]
    if allowed_eras and norm(idea["era"]) not in allowed_eras:
        raise HardFail("la época no está permitida")
    if idea.get("object_role") != "mechanism":
        raise HardFail("el objeto es decorativo; debe ser el mecanismo de la regla")
    object_tokens = [token for token in norm(idea["object"]).split() if len(token) >= 4]
    rule_text = norm(idea["rule"])
    if object_tokens and not any(token in rule_text for token in object_tokens):
        raise HardFail("la regla no utiliza el objeto como mecanismo")
    if not re.search(r"\b(debes|tienes que|no |nunca |jamas )", rule_text):
        raise HardFail("la regla no contiene una acción concreta")
    if re.search(r"\b(primer objeto|algo|cosas|deudas pendientes)\b", rule_text):
        raise HardFail("la regla contiene una referencia ambigua")
    if not CONDITION.search(norm(idea["rule"])):
        raise HardFail("la regla no contiene una condición rompible")
    if len(str(idea["consequence"])) < 15:
        raise HardFail("la consecuencia no es visible ni concreta")
    if recent_families and idea["family"] in recent_families[-5:]:
        raise HardFail(f"familia repetida en los últimos cinco episodios: {idea['family']}")
    combined = text_of(idea)
    for pattern, label in ((GORE, "gore"), (EPIC, "magia épica"), (LEGENDS, "leyenda famosa"), (CREATORS, "otro creador")):
        if pattern.search(combined):
            raise HardFail(f"contiene {label}")
    if isinstance(monster, dict) and monster.get("voice_line") and count_words(monster["voice_line"]) > 12:
        raise HardFail("la frase del monstruo supera 12 palabras")
    idea["monster"] = monster


def validate_beat_sheet(beat_sheet: dict[str, Any], expected: float = 40.0, max_scenes: int = 6) -> None:
    scenes = beat_sheet.get("scenes", []) if isinstance(beat_sheet, dict) else []
    if not 1 <= len(scenes) <= max_scenes:
        raise HardFail(f"número de escenas inválido: {len(scenes)}")
    previous = 0.0
    for scene in scenes:
        if float(scene.get("start", -1)) != previous:
            raise HardFail("las escenas no son contiguas")
        end = float(scene.get("end", -1))
        if end <= previous:
            raise HardFail("escena sin duración positiva")
        previous = end
    if abs(previous - expected) > 0.001:
        raise HardFail(f"duración del beat sheet: {previous}s, esperados {expected}s")
    if not any(scene.get("clue") and float(scene["start"]) < 8 for scene in scenes):
        raise HardFail("no hay pista visual antes del segundo 8")


def validate_script(script: dict[str, Any], winner: dict[str, Any], forbidden_monsters: list[str] | None = None) -> None:
    if not isinstance(script, dict) or not script.get("script"):
        raise HardFail("no hay texto de guion")
    words = count_words(script["script"])
    if not 95 <= words <= 105:
        raise HardFail(f"el guion tiene {words} palabras; se esperan 95-105")
    monster = winner["monster"]["name"]
    if norm(script.get("monster")) != norm(monster):
        raise HardFail("el guion usa un monstruo distinto al ganador")
    if forbidden_monsters:
        for name in forbidden_monsters:
            if norm(name) != norm(monster) and norm(name) in norm(script["script"]):
                raise HardFail(f"monstruo intruso: {name}")
    texts = script.get("on_screen_text", [])
    if isinstance(texts, str):
        texts = [texts]
    for overlay in texts:
        if count_words(overlay) > 5:
            raise HardFail(f"texto en pantalla demasiado largo: {overlay!r}")
    combined = text_of(script)
    for pattern, label in ((GORE, "gore"), (SHARP, "violencia gráfica"), (EPIC, "magia épica"),
                           (LEGENDS, "leyenda famosa"), (CREATORS, "otro creador")):
        if pattern.search(combined):
            raise HardFail(f"guion con {label}")

def validate_production(production: dict[str, Any], expected_scenes: int = 4) -> None:
    """Comprueba que la dirección no contradice las reglas visuales del canal."""
    if not isinstance(production, dict):
        raise HardFail("producción no es un objeto JSON")
    storyboard = production.get("storyboard", [])
    if not isinstance(storyboard, list):
        raise HardFail("storyboard no es una lista")
    if len(storyboard) != expected_scenes:
        raise HardFail(f"storyboard tiene {len(storyboard)} escenas; se esperan {expected_scenes}")
    for scene in storyboard:
        text = scene.get("text", "") if isinstance(scene, dict) else ""
        if text and count_words(text) > 5:
            raise HardFail(f"texto de producción supera cinco palabras: {text!r}")
