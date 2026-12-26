"""Términos controlados por brief y localización."""
from __future__ import annotations
import re
import unicodedata

CONDITIONAL = set()
FORBIDDEN = {"inventario", "servidor", "chat", "robux", "bloxburg", "obby", "cuenta", "suspender", "expulsar", "misión", "mision"}

def norm(value: str) -> str:
    text = unicodedata.normalize("NFD", str(value or "").lower())
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn")

def check_terms(text: str, allowed_terms: list[str] | None = None) -> list[str]:
    allowed = {norm(term) for term in (allowed_terms or [])}
    found = set(re.findall(r"[a-z0-9]+", norm(text)))
    errors = []
    for term in found & FORBIDDEN:
        errors.append(f"término prohibido: {term}")
    for term in found & CONDITIONAL:
        if term not in allowed:
            errors.append(f"término no autorizado en este brief: {term}")
    return errors

def validate_title(title: str, winner: dict, allowed_terms: list[str] | None = None) -> list[str]:
    errors = check_terms(title, allowed_terms)
    pool = norm(winner.get("rule", "") + " " + winner.get("location", "")).split()
    if not any(token in pool for token in norm(title).split()):
        errors.append("título sin anclaje en la regla o la localización")
    return errors
