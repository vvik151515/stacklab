"""P1 gy-terheles: két hiba egy napi jelentésben."""


def check_average(solution, stdout):
    """az átlag 55.0 (zárójel az összeg körül)"""
    assert abs(solution.atlag - 55.0) < 1e-9, (
        f"az atlag 55.0 kellene legyen, de {solution.atlag} lett: "
        "az osztás előbb jön, mint az összeadás, ezért az összeget zárójelezni kell"
    )


def check_percentage(solution, stdout):
    """a foglaltság 78.0 (a mentés utáni értékkel számolva)"""
    assert abs(solution.szazalek - 78.0) < 1e-9, (
        f"a szazalek 78.0 kellene legyen, de {solution.szazalek} lett: "
        "a százalékot a mentés utáni foglalt_gb értékkel kell számolni, a += 25 után"
    )


def check_inputs_kept(solution, stdout):
    """a mért adatok változatlanok"""
    got = (solution.terheles1, solution.terheles2, solution.terheles3, solution.meret_gb, solution.foglalt_gb)
    assert got == (40, 55, 70, 500, 390), f"a mért adatokat ne írd át; ezt kaptam: {got}"


def check_output(solution, stdout):
    """a két sor kiírása"""
    assert "Átlagos CPU-terhelés: 55.0 %" in stdout, f"az átlag sora hiányzik vagy rossz: {stdout.strip()!r}"
    assert "Lemezfoglaltság: 78.0 %" in stdout, f"a foglaltság sora hiányzik vagy rossz: {stdout.strip()!r}"


def check_other_input(solution, stdout):
    """más mérésekkel is helyes (40, 40, 70: az átlag 50.0)"""
    names, _ = run_with({"terheles1": 40, "terheles2": 40, "terheles3": 70, "meret_gb": 1000})  # noqa: F821
    got = (round(names["atlag"], 6), round(names["szazalek"], 6))
    assert got == (50.0, 39.0), (
        f"40, 40, 70 terhelésnél és 1000 GB-os lemeznél 50.0 és 39.0 kellene, de {got} lett: "
        "mindhárom mérés számítson bele az átlagba, és a változókból számolj"
    )
