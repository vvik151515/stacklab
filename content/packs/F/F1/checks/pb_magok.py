"""F1 pb-magok: a terhelés magokban kifejezve."""

# ruff: noqa: F821 - the check runner provides run_with


def _is(out, cores, load, want):
    before = out.split("magnyi")[0].split()
    assert before and before[-1] == want and "magnyi munka" in out, (
        f"{cores} mag, {load}%: '{want} magnyi munka' kellene, ez jött: {out.strip()!r}"
    )


def _shown(cores, load, want):
    _is(run_with({"magok": cores, "terheles_szazalek": load})[1], cores, load, want)


def check_shown(solution, stdout):
    """a kiinduló gép"""
    _is(stdout, 8, 12.5, "1.0")


def check_other(solution, stdout):
    """más gépek"""
    _shown(16, 25, "4.0")
    _shown(4, 100, "4.0")
    _shown(6, 40, "2.4")
