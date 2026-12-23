"""One moment on the clocks of several places, step by step: also in the night when the clocks are changed."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

SOURCE = {"kind": "run", "label": "a Python zoneinfo moduljából"}
DAYS = ("hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap")
MAX_FRAMES = 60
MAX_PLACES = 4


def frames(start: str, every: int, count: int, zones: list[str]) -> dict[str, Any]:
    """``start`` is a moment in UTC. ``wall`` holds the minutes a clock on the wall would have counted since then."""
    if not 1 <= count <= MAX_FRAMES or not 1 <= every <= 24 * 60 or not 1 <= len(zones) <= MAX_PLACES:
        raise ValueError(f"Legfeljebb {MAX_FRAMES} lépés és {MAX_PLACES} hely fér az ábrára.")
    try:
        first = datetime.fromisoformat(start).replace(tzinfo=UTC)
        places = [ZoneInfo(z) for z in zones]
    except (ValueError, ZoneInfoNotFoundError) as exc:
        raise ValueError(f"Hibás időpont vagy időzóna: {exc}") from exc
    out = []
    for k in range(count):
        moment = first + timedelta(minutes=k * every)
        out.append([_shown(moment, first, zone) for zone in places])
    return {"source": SOURCE, "every": every, "frames": out}


def _shown(moment: datetime, first: datetime, zone: ZoneInfo) -> dict[str, Any]:
    here = moment.astimezone(zone)
    passed = here.replace(tzinfo=None) - first.astimezone(zone).replace(tzinfo=None)
    offset = here.utcoffset() or timedelta()
    return {
        "time": here.strftime("%H:%M"),
        "date": here.strftime("%Y-%m-%d"),
        "day": DAYS[here.weekday()],
        "offset": int(offset.total_seconds()) // 60,
        "text": here.isoformat(sep=" "),
        "again": here.fold == 1,
        "wall": int(passed.total_seconds()) // 60,
    }
