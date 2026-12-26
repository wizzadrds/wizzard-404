"""QA sin LLM: reglas contables y repetibles."""
from __future__ import annotations

from typing import Any
try:
    from .validators import HardFail, count_words, norm, text_of, GORE, EPIC, LEGENDS, CREATORS, SHARP
    from .lexicon import check_terms
except ImportError:
    from validators import HardFail, count_words, norm, text_of, GORE, EPIC, LEGENDS, CREATORS, SHARP
    from lexicon import check_terms


def run_qa(script: dict[str, Any], beat_sheet: dict[str, Any], winner: dict[str, Any], brief: dict[str, Any], production: dict[str, Any] | None = None) -> dict[str, Any]:
    failures: list[str] = []
    words = count_words(script.get("script", ""))
    if not 95 <= words <= 105:
        failures.append(f"palabras={words}, esperado=95-105")
    scenes = beat_sheet.get("scenes", [])
    if not scenes or float(scenes[-1].get("end", 0)) != float(brief.get("duration_seconds", 40)):
        failures.append("beat sheet no termina en la duración objetivo")
    if not any(s.get("clue") and float(s.get("start", 99)) < 8 for s in scenes):
        failures.append("falta pista antes del segundo 8")
    if norm(script.get("monster")) != norm(winner.get("monster", {}).get("name")):
        failures.append("monstruo del guion distinto al ganador")
    if production is not None:
        for scene in production.get("storyboard", []) if isinstance(production, dict) else []:
            overlay = scene.get("text", "") if isinstance(scene, dict) else ""
            if overlay and count_words(overlay) > 5:
                failures.append(f"texto de producción supera cinco palabras: {overlay!r}")
    combined = text_of(script)
    failures.extend(check_terms(combined, []))
    for pattern, label in ((GORE, "gore"), (SHARP, "violencia gráfica"), (EPIC, "magia épica"),
                           (LEGENDS, "leyenda famosa"), (CREATORS, "otro creador")):
        if pattern.search(combined):
            failures.append(label)
    return {
        "passed": not failures,
        "failures": failures,
        "warnings": [],
        "metrics": {"word_count": words, "duration_seconds": brief.get("duration_seconds", 40),
                    "scene_count": len(scenes)},
        "required_revision": bool(failures),
    }
