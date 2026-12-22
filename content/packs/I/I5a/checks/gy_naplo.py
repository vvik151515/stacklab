"""I5a gy-naplo: hibafajták gyakorisága."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_counts(solution, stdout):
    """darabszám szerint, a leggyakoribb elöl"""
    lines = ["AError: x", "BError: y", "BError: z: w", "CError: q", "BError:"]
    _eq(solution.osszegez(lines), [("BError", 3), ("AError", 1), ("CError", 1)], f"osszegez({lines})")


def check_ties(solution, stdout):
    """azonos darabszámnál betűrend"""
    lines = ["ZError: x", "AError: x", "MError: x", "MError: x"]
    _eq(solution.osszegez(lines), [("MError", 2), ("AError", 1), ("ZError", 1)], f"osszegez({lines})")


def check_ignored(solution, stdout):
    """kettőspont nélküli és nem hibával kezdődő sorok"""
    lines = ["KeyError", "note: the error is not here", "TypeError in line 3: x", "Warning: x", ""]
    _eq(solution.osszegez(lines), [], f"osszegez({lines})")


def check_spaces(solution, stdout):
    """a sor eleji szóközök nem számítanak"""
    lines = ["   KeyError: 'a'", "KeyError: 'b'"]
    _eq(solution.osszegez(lines), [("KeyError", 2)], f"osszegez({lines})")
