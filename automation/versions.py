"""Historial append-only de guiones."""
from __future__ import annotations

import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
VERSIONS = ROOT / "data" / "versions"


def save_version(short_id: str, script: str, parent: str | None, cause: str) -> str:
    VERSIONS.mkdir(parents=True, exist_ok=True)
    path = VERSIONS / f"{short_id}.jsonl"
    sequence = 1
    if path.exists():
        sequence = sum(1 for _ in path.open(encoding="utf-8")) + 1
    version_id = f"{short_id}-v{sequence:03d}"
    previous = ""
    if parent and path.exists():
        records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if records:
            previous = records[-1].get("script", "")
    diff = "".join(difflib.unified_diff(previous.splitlines(True), script.splitlines(True), lineterm=""))
    record: dict[str, Any] = {
        "id": version_id, "parent": parent, "cause": cause,
        "sha256": hashlib.sha256(script.encode("utf-8")).hexdigest(),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "script": script, "diff": diff,
    }
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    return version_id
