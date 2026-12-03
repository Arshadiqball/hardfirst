"""Training order is kept only when the first note is difficulty 1."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['tinycurriculum']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import tinycurriculum

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, notes):
    ordered = tinycurriculum.rank(notes)
    config = tinycurriculum.training_config(ordered)
    if ordered[0]["difficulty"] > 1:
        return _refuse("starts hard")
    return _keep(directory, config["order"][0])
