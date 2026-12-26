"""Registro de entidades del episodio para evitar deriva entre etapas."""
from __future__ import annotations
from typing import Any

REQUIRED = {"monster", "object", "location", "custom", "rule", "clue", "consequence"}

def build(winner: dict[str, Any]) -> list[dict[str, str]]:
    monster = winner["monster"]["name"]
    return [
        {"id": "monster", "type": "monster", "label": monster, "role": "mechanism"},
        {"id": "object", "type": "object", "label": str(winner["object"]), "role": winner.get("object_role", "mechanism")},
        {"id": "location", "type": "location", "label": str(winner["location"]), "role": "context"},
        {"id": "custom", "type": "custom", "label": str(winner["custom"]), "role": "context"},
        {"id": "rule", "type": "rule", "label": str(winner["rule"]), "role": "mechanism"},
        {"id": "clue", "type": "clue", "label": str(winner["visual_clue"]), "role": "trigger"},
        {"id": "consequence", "type": "consequence", "label": str(winner["consequence"]), "role": "trigger"},
    ]

def labels(entities: list[dict[str, str]]) -> set[str]:
    return {str(entity["label"]).lower() for entity in entities}

def validate_traceability(text: str, entities: list[dict[str, str]]) -> set[str]:
    """Devuelve sustantivos sospechosos; no intenta comprender todo el español."""
    known = labels(entities) | {"avatar", "tienda", "pueblo", "regla", "servidor", "jugador", "puerta", "luz", "luces"}
    words = {word.strip(".,:;!?¿¡()").lower() for word in text.split()}
    return {word for word in words if len(word) >= 5 and word not in known}
