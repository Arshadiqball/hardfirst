"""tinycurriculum — train a small adapter from easy notes to hard ones."""
from __future__ import annotations


def rank(notes: list[dict]) -> list[dict]:
    if not notes:
        raise ValueError("notes required")
    cleaned = []
    for note in notes:
        text = str(note.get("text", "")).strip()
        difficulty = note.get("difficulty")
        if not text or not isinstance(difficulty, int) or isinstance(difficulty, bool):
            raise ValueError("text and integer difficulty required")
        if difficulty < 1:
            raise ValueError("difficulty must be >= 1")
        cleaned.append({"text": text, "difficulty": difficulty})
    return sorted(cleaned, key=lambda note: (note["difficulty"], note["text"]))


def training_config(ordered: list[dict]) -> dict:
    if not ordered:
        raise ValueError("ordered notes required")
    return {"order": [note["text"] for note in ordered], "epochs": 1}
