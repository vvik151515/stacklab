"""A text as characters, code points and bytes, and what another code page makes of the same bytes."""

from __future__ import annotations

import unicodedata
from typing import Any

SOURCE = {"kind": "run", "label": "valódi átalakítás Pythonban"}
CODECS = ("utf-8", "cp1250", "cp1252", "cp852", "latin-1", "ascii")
INVISIBLE = {"Cc", "Cf", "Mn", "Zs", "Zl", "Zp"}  # nothing to see on the screen, or only on the letter before


def _lead(byte: int) -> int:
    """How many bits of a UTF-8 byte tell its role: 0, 10, 110, 1110 or 11110."""
    for bits, start in ((1, 0b0), (2, 0b10), (3, 0b110), (4, 0b1110), (5, 0b11110)):
        if byte >> (8 - bits) == start:
            return bits
    return 0


def _encode(char: str, codec: str) -> tuple[bytes, bool]:
    try:
        return char.encode(codec), False
    except UnicodeEncodeError:
        return b"?", True


def show(text: str, write: str = "utf-8", read: str | None = None) -> dict[str, Any]:
    chars: list[dict[str, Any]] = []
    data = b""
    for char in text:
        encoded, lost = _encode(char, write)
        data += encoded
        chars.append(
            {
                "ch": char,
                "code": f"U+{ord(char):04X}",
                "name": unicodedata.name(char, "névtelen vezérlő karakter"),
                "hidden": char != " " and unicodedata.category(char) in INVISIBLE,
                "lost": lost,
                "bytes": [
                    {"hex": f"{b:02X}", "bits": f"{b:08b}", "lead": _lead(b) if write == "utf-8" else 0}
                    for b in encoded
                ],
            }
        )
    out: dict[str, Any] = {"source": SOURCE, "chars": chars, "length": len(text), "size": len(data)}
    if read:
        try:
            out["read"] = {"text": data.decode(read), "error": None}
        except UnicodeDecodeError as exc:
            out["read"] = {"text": data.decode(read, errors="replace"), "error": f"UnicodeDecodeError: {exc}"}
        out["read"]["same"] = out["read"]["text"] == text
    return out
