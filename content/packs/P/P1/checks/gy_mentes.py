"""P1 gy-mentes: egy mentés átviteli ideje."""

def check_seconds(solution, stdout):
    """250 GB 100 Mbit/s-on 20 000 másodperc"""
    assert solution.masodperc == 20000, (
        f"a masodperc 20000 kellene legyen, de {solution.masodperc} lett; "
        "a bájtot 8-cal szorozva kapod a bitet, és mindkét előtag tízes alapú (1000)"
    )


def check_hours_minutes(solution, stdout):
    """5 óra 33 perc"""
    got = (solution.ora, solution.perc)
    assert got == (5, 33), f"az ora és a perc értéke (5, 33) kellene legyen, de {got} lett"
    assert "-5" not in stdout and "5 óra 33 perc" in stdout, f"a kimenetben az '5 óra 33 perc' szöveget vártam, ez jött: {stdout.strip()!r}"


def check_other_input(solution, stdout):
    """más adatokkal is helyes (90 GB, 1000 Mbit/s: 720 s = 0 óra 12 perc)"""
    names, _ = run_with({"mentes_gb": 90, "savszel_mbit": 1000})  # noqa: F821 - the check runner provides it
    got = (names.get("masodperc"), names.get("ora"), names.get("perc"))
    assert got == (720, 0, 12), (
        f"90 GB és 1000 Mbit/s esetén (720, 0, 12) kellene, de {got} lett: a változókból számolj, ne kézzel beírt számokból"
    )
