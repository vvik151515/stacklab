from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def meghivo(kezdet, zona):
    itt = kezdet.replace(tzinfo=timezone.utc)
    return itt.astimezone(ZoneInfo(zona)).strftime("%Y-%m-%d %H:%M")
