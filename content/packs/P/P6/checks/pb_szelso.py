"""P6 pb-szelso: darabszám, első és utolsó elem."""

# ruff: noqa: F821 - the check runner provides run_with


def _lines(data=None):
    out = run_with(data)[1] if data else run_with({})[1]
    return [line.strip() for line in out.splitlines() if line.strip()]


def check_sample(solution, stdout):
    """az öt mérés: 5 és 6"""
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert got == ["Mérések: 5", "Változás: 6"], f"'Mérések: 5' és 'Változás: 6' kellene, ez jött: {got}"


def check_other(solution, stdout):
    """más hosszúságú lista, lehűléssel is"""
    for data, want in (
        ([9, 12, 3], ["Mérések: 3", "Változás: -6"]),
        ([1, 2, 3, 4, 5, 6, 30], ["Mérések: 7", "Változás: 29"]),
        ([15], ["Mérések: 1", "Változás: 0"]),
    ):
        got = _lines({"meresek": data})
        assert got == want, f"a {data} mérésekre {want} kellene, ez jött: {got}"
