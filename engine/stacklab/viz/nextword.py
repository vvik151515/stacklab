"""A counting language model on the learner's own sentences: what may come next, and which sentence it comes from."""

from __future__ import annotations

from typing import Any

SOURCE = {"kind": "run", "label": "valódi számlálás a mondatokon"}
START = "<"
MARKS = ".,!?"
MAX_SENTENCES = 12
MAX_WORDS = 30


def split(sentence: str) -> list[str]:
    """Lower-case words, the marks on their own, and a full stop where the end is not marked."""
    sentence = sentence.lower()
    for mark in MARKS:
        sentence = sentence.replace(mark, f" {mark} ")
    words = sentence.split()
    return words if words and words[-1] in ".!?" else [*words, "."]


def show(text: str, path: list[str], context: int = 1) -> dict[str, Any]:
    """The continuations after ``path``, and the sentences behind each step taken so far."""
    lines = [line.strip() for line in text.splitlines() if line.strip()][:MAX_SENTENCES]
    sentences = [split(line) for line in lines]
    seen: dict[tuple[str, ...], dict[str, list[int]]] = {}
    for number, words in enumerate(sentences, 1):
        row = [START] * context + words
        for at in range(context, len(row)):
            seen.setdefault(tuple(row[at - context : at]), {}).setdefault(row[at], []).append(number)

    row, steps = [START] * context, []
    for word in path[:MAX_WORDS]:
        found = seen.get(tuple(row[-context:]), {}).get(word)
        if not found:
            break
        steps.append({"word": word, "from": sorted(set(found))})
        row.append(word)
    after = seen.get(tuple(row[-context:]), {})
    total = sum(len(found) for found in after.values())
    taken = row[context:]
    return {
        "source": SOURCE,
        "lines": lines,
        "steps": steps,
        "known": row[-context:],
        "options": [
            {"word": word, "count": len(found), "share": len(found) / total, "from": sorted(set(found))}
            for word, found in after.items()
        ],
        "done": bool(steps) and not after,
        "same": [number for number, words in enumerate(sentences, 1) if words == taken],
        "full": len(steps) >= MAX_WORDS,
    }
