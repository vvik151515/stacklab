from datetime import datetime
from zoneinfo import ZoneInfo


def meghivo(kezdet, zona):
    ott = kezdet.replace(tzinfo=ZoneInfo(zona))
    return ott.astimezone(ZoneInfo("Europe/Budapest")).strftime("%Y-%m-%d %H:%M")
