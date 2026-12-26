"""Guardián semántico: exige checks completos antes de aceptar un episodio."""
from __future__ import annotations
from typing import Any
from validators import HardFail

CHECKLIST = ("logic", "entities", "title", "terms", "clarity", "terror", "retention", "canon", "visual")

def assert_complete(result: dict[str, Any]) -> None:
    checks = result.get("checks", []) if isinstance(result, dict) else []
    values = {item.get("name"): item.get("passed") for item in checks if isinstance(item, dict)}
    missing = set(CHECKLIST) - set(values)
    if missing:
        raise HardFail(f"guardián semántico sin checks: {sorted(missing)}")
    issues = result.get("issues", [])
    for name, passed in values.items():
        if not passed and not any(issue.get("criterion") == name for issue in issues):
            raise HardFail(f"check {name} falló sin issue asociado")
