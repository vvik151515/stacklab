"""P7 v-szoftver: gépek szerinti leltárból szoftver szerinti."""

import copy


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


TEXT = "pc02: vedelem\npc01: openssl, putty,vedelem\npc04:\npc03: openssl"
MACHINES = {"pc02": {"vedelem"}, "pc01": {"openssl", "putty", "vedelem"}, "pc04": set(), "pc03": {"openssl"}}


def check_read(solution, stdout):
    """beolvas: gép és halmaz, üres gép is lehet"""
    _eq(solution.beolvas(TEXT), MACHINES, "beolvas(négy gép)")


def check_by_software(solution, stdout):
    """szoftverenkent: rendezett géplista"""
    want = {"openssl": ["pc01", "pc03"], "putty": ["pc01"], "vedelem": ["pc01", "pc02"]}
    _eq(solution.szoftverenkent(copy.deepcopy(MACHINES)), want, "szoftverenkent(négy gép)")


def check_missing(solution, stdout):
    """hianyos: csak ahol hiányzik valami, rendezve"""
    want = {"pc02": ["openssl"], "pc03": ["vedelem"], "pc04": ["openssl", "vedelem"]}
    _eq(solution.hianyos(copy.deepcopy(MACHINES), ["vedelem", "openssl"]), want, "hianyos(négy gép, két kötelező)")
    _eq(solution.hianyos(copy.deepcopy(MACHINES), []), {}, "hianyos(négy gép, nincs kötelező)")


def check_untouched(solution, stdout):
    """a kapott adatok nem változnak"""
    machines = copy.deepcopy(MACHINES)
    solution.szoftverenkent(machines)
    solution.hianyos(machines, ["vedelem"])
    assert machines == MACHINES, "a kapott szótár vagy valamelyik halmaza megváltozott"
