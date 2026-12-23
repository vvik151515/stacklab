from datetime import datetime, timezone


def jelentkezes(sor):
    """(világidő, név) egy sorból."""
    mikor, nev = sor.split(" ")
    return datetime.fromisoformat(mikor).astimezone(timezone.utc), nev


with open("jelentkezesek.txt", encoding="utf-8") as f:
    sorrend = sorted([jelentkezes(sor) for sor in f.read().splitlines()], reverse=True)

for mikor, nev in sorrend:
    print(mikor.isoformat(), nev)
