"""A small byte-pair-encoding (BPE) trainer, run for real on a tiny corpus.

The algorithm follows Sennrich et al. (2016), "Neural Machine Translation of
Rare Words with Subword Units": start from characters, count adjacent pairs,
merge the most frequent pair into a new symbol, repeat. Real tokenizers work
on bytes and on corpora of many gigabytes; this one shows the mechanism.
"""

from __future__ import annotations

from collections import Counter
from itertools import pairwise
from typing import Any

SOURCE = {"kind": "run", "label": "valódi futás: mini-BPE egy kis korpuszon"}
END = "·"  # marks the end of a word, so "na" at the end differs from "na" inside


def _pairs(words: dict[tuple[str, ...], int]) -> Counter[tuple[str, str]]:
    counts: Counter[tuple[str, str]] = Counter()
    for symbols, freq in words.items():
        for a, b in pairwise(symbols):
            counts[(a, b)] += freq
    return counts


def _merge(symbols: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    out: list[str] = []
    i = 0
    while i < len(symbols):
        if i + 1 < len(symbols) and (symbols[i], symbols[i + 1]) == pair:
            out.append(symbols[i] + symbols[i + 1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return tuple(out)


def train(corpus: str, merges: int = 10) -> dict[str, Any]:
    words = Counter(corpus.lower().split())
    state = {(*w, END): n for w, n in words.items()}
    steps: list[dict[str, Any]] = [{"merge": None, "count": 0, "words": _show(state)}]
    learned: list[list[str]] = []
    for _ in range(merges):
        counts = _pairs(state)
        if not counts:
            break
        # Ties are broken by the pair itself, so every run gives the same result.
        pair, count = min(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        if count < 2:
            break
        state = {_merge(s, pair): n for s, n in state.items()}
        learned.append(list(pair))
        steps.append({"merge": list(pair), "count": count, "words": _show(state)})
    return {"source": SOURCE, "corpus": corpus, "merges": learned, "steps": steps}


def encode(word: str, merges: list[list[str]]) -> list[str]:
    symbols: tuple[str, ...] = (*word.lower(), END)
    for a, b in merges:
        symbols = _merge(symbols, (a, b))
    return list(symbols)


def _show(state: dict[tuple[str, ...], int]) -> list[dict[str, Any]]:
    return [{"symbols": list(s), "count": n} for s, n in sorted(state.items(), key=lambda kv: (-kv[1], kv[0]))]
