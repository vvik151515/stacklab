"""P1 gy-vege: mikor végez a mentés az óra szerint."""

# ruff: noqa: F821 - the check runner provides numbers and run_with


def _ends(told, hour, minute, **data):
    _, out = run_with(data)
    got = [float(n) for n in numbers(out)[-2:]]
    want = f"{hour} óra {minute} perc"
    assert got == [hour, minute], f"{told} {want} a befejezés ideje, de az utolsó sor ez: {out.strip().splitlines()[-1:]}"


def check_last_line(solution, stdout):
    """az utolsó sor: Vége: 4 óra 56 perc"""
    last = " ".join((stdout.strip().splitlines() or [""])[-1].split())
    assert last == "Vége: 4 óra 56 perc", f"az utolsó sor 'Vége: 4 óra 56 perc' legyen, de ez jött: {last!r}"


def check_before_midnight(solution, stdout):
    """éjfél előtt is jó: 90 GB, 1000 Mbit/s, 20 órakor indul, 50 százalék"""
    _ends(
        "90 GB, 1000 Mbit/s, 20 órai indulás és 50% esetén", 20, 24,
        mentes_gb=90, savszel_mbit=1000, indul_ora=20, hasznalhato=50,
    )


def check_midnight(solution, stdout):
    """pontosan éjfélkor: 90 GB, 100 Mbit/s, 22 órakor indul, 100 százalék"""
    _ends("90 GB, 100 Mbit/s és 100% esetén", 0, 0, mentes_gb=90, savszel_mbit=100, indul_ora=22, hasznalhato=100)


def check_big(solution, stdout):
    """nagy mentés: 500 GB, 18 órakor indul, 80 százalék"""
    _ends("500 GB és 18 órai indulás esetén", 7, 53, mentes_gb=500, indul_ora=18)
