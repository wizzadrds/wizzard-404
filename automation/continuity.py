"""Continuidad: evita repetir la misma identidad narrativa."""
from __future__ import annotations
import re
import unicodedata
from typing import Any

ARTICLES = {"el", "la", "los", "las", "de", "del", "un", "una"}
SHAPES = {
    "inmovilizacion": r"congel|bucle|paraliz|atrapad|quieto|detenid",
    "perdida": r"desaparec|se borra|se pierde|sin inventario",
    "sustitucion": r"reemplaz|ocupa tu lugar|cambia de cuerpo",
    "expulsion": r"expuls|te saca|se cierra|te deja fuera",
}

def norm(value: Any) -> str:
    text = unicodedata.normalize("NFD", str(value or "").lower())
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn")

def archetype(name: str) -> str:
    tokens = [token for token in norm(name).split() if token not in ARTICLES]
    return tokens[0] if tokens else ""

def consequence_shape(text: str) -> str:
    value = norm(text)
    for shape, pattern in SHAPES.items():
        if re.search(pattern, value):
            return shape
    return "otra"

def check(idea: dict[str, Any], previous: list[dict[str, str]] | None = None) -> list[str]:
    previous = previous or []
    warnings = []
    current_arch = archetype(idea["monster"]["name"])
    current_shape = consequence_shape(idea["consequence"])
    recent_arch = [item.get("archetype", "") for item in previous[-2:]]
    recent_shapes = [item.get("shape", "") for item in previous[-2:]]
    if current_arch in recent_arch:
        warnings.append(f"arquetipo repetido: {current_arch}")
    if current_shape in recent_shapes:
        warnings.append(f"forma de consecuencia repetida: {current_shape}")
    return warnings

def fingerprint(idea: dict[str, Any]) -> dict[str, str]:
    return {"archetype": archetype(idea["monster"]["name"]),
            "shape": consequence_shape(idea["consequence"]),
            "object": norm(idea["object"])}
