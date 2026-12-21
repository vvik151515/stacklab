"""Next-token sampling, simulated on a small, fixed distribution.

The steps follow the decoding methods as documented for Hugging Face
`transformers` (generation strategies) and llama.cpp's sampler chain:
temperature scaling of the logits, softmax, then top-k and top-p (nucleus)
filtering, renormalisation, and a draw with a seeded generator. Greedy
decoding takes the most probable token.
"""

from __future__ import annotations

import math
import random
from typing import Any

SOURCE = {"kind": "simulation", "label": "szimuláció: rögzített logitokkal, modell nélkül"}


def softmax(logits: list[float]) -> list[float]:
    top = max(logits)
    exps = [math.exp(x - top) for x in logits]  # subtracting the max keeps exp() from overflowing
    total = sum(exps)
    return [e / total for e in exps]


def sample(
    tokens: list[str],
    logits: list[float],
    temperature: float = 1.0,
    top_k: int = 0,
    top_p: float = 1.0,
    seed: int = 0,
    draws: int = 20,
) -> dict[str, Any]:
    if len(tokens) != len(logits) or not tokens:
        raise ValueError("tokens and logits must be non-empty and of equal length")
    greedy_index = max(range(len(logits)), key=lambda i: logits[i])
    if temperature <= 0:
        probs = [1.0 if i == greedy_index else 0.0 for i in range(len(logits))]
    else:
        probs = softmax([x / temperature for x in logits])
    order = sorted(range(len(tokens)), key=lambda i: -probs[i])
    keep = set(order)
    if top_k > 0:
        keep &= set(order[:top_k])
    if top_p < 1.0:
        cumulative, nucleus = 0.0, set()
        for i in order:
            nucleus.add(i)
            cumulative += probs[i]
            if cumulative >= top_p:
                break
        keep &= nucleus
    kept_total = sum(probs[i] for i in keep)
    final = [probs[i] / kept_total if i in keep else 0.0 for i in range(len(tokens))]
    rng = random.Random(seed)  # noqa: S311 - a teaching simulation, not cryptography
    picks = rng.choices(range(len(tokens)), weights=final, k=draws)
    return {
        "source": SOURCE,
        "tokens": tokens,
        "logits": logits,
        "probs": probs,
        "kept": [i in keep for i in range(len(tokens))],
        "final": final,
        "greedy": greedy_index,
        "draws": picks,
        "params": {"temperature": temperature, "top_k": top_k, "top_p": top_p, "seed": seed},
    }
