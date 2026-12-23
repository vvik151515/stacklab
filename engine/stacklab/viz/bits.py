"""One row of bits and the numbers it can stand for: unsigned, signed, hexadecimal, or switches under a mask."""

from __future__ import annotations

from typing import Any

SOURCE = {"kind": "run", "label": "valódi számítás Pythonban"}
OPS = {"&": lambda a, b: a & b, "|": lambda a, b: a | b, "^": lambda a, b: a ^ b}


def _sum(weights: list[int]) -> str:
    """128 + 64 + 8, or −128 + 64 with a real minus sign; 0 when no bit is on."""
    text = " + ".join(str(w) for w in weights) or "0"
    return text.replace("-", "−")


def _row(value: int, width: int) -> list[int]:
    return [value >> k & 1 for k in range(width - 1, -1, -1)]


def read(value: int, width: int, mask: int | None = None, op: str = "&") -> dict[str, Any]:
    value %= 2**width
    weights = [2**k for k in range(width - 1, -1, -1)]
    signed_weights = [-weights[0], *weights[1:]]
    row = _row(value, width)
    signed = sum(w for w, bit in zip(signed_weights, row, strict=True) if bit)
    out: dict[str, Any] = {
        "source": SOURCE,
        "value": value,
        "weights": weights,
        "bits": row,
        "sum": _sum([w for w, bit in zip(weights, row, strict=True) if bit]),
        "signed": signed,
        "signed_sum": _sum([w for w, bit in zip(signed_weights, row, strict=True) if bit]),
        "hex": f"{value:0{width // 4}X}",
    }
    if mask is not None:
        mask %= 2**width
        result = OPS[op](value, mask)
        out["mask"] = {"value": mask, "bits": _row(mask, width)}
        out["result"] = {"value": result, "bits": _row(result, width)}
    return out
