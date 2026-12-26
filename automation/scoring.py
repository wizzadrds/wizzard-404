"""Puntuación determinista de ideas."""
from __future__ import annotations

from typing import Any


def score_idea(idea: dict[str, Any]) -> dict[str, int]:
    fields = ("title", "object", "custom", "rule", "consequence")
    completeness = sum(bool(idea.get(field)) for field in fields)
    clues = bool(idea.get("visual_clue") or idea.get("signal"))
    score = {
        "completeness": completeness * 10,
        "visual_hook": 15 if clues else 5,
        "rule_clarity": 15 if len(str(idea.get("rule", ""))) >= 25 else 7,
        "consequence": 15 if len(str(idea.get("consequence", ""))) >= 25 else 7,
        "production": 15 if len(str(idea.get("production_note", ""))) >= 10 else 8,
        "object_role": 15 if idea.get("object_role") == "mechanism" else 0,
        "archetype_novelty": 10 if idea.get("continuity", {}).get("archetype") else 5,
        "consequence_novelty": 10 if idea.get("continuity", {}).get("shape") == "otra" else 5,
    }
    score["total"] = sum(score.values())
    return score


def select_winner(ideas: list[dict[str, Any]]) -> dict[str, Any]:
    if not ideas:
        raise ValueError("no hay ideas válidas")
    winner = max(ideas, key=lambda idea: (idea.get("score", {}).get("total", 0), idea.get("id", "")))
    return winner
