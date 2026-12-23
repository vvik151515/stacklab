"""D2 gy-terv: mit és hogyan érdemes tesztelni."""

# ruff: noqa: F821 - the check runner provides predicted


def check_table(solution, stdout):
    """ahol a helyes eredmény előre leírható"""
    predicted("a", "táblázat", "ugyanarra a két bemenetre mindig ugyanaz a díj jár")
    predicted("e", "táblázat", "két foglalásról a leírás megmondja, ütköznek-e")


def check_outside(solution, stdout):
    """ahol az eredmény kívülről is függ"""
    predicted("b", "paraméter", "az eredmény az órától függ, ezt előbb kívülről kell megadni")
    predicted("d", "paraméter", "a véletlen miatt nincs előre leírható eredmény")


def check_eye(solution, stdout):
    """amiről a szem dönt"""
    predicted("c", "szemmel", "a kinézetről nincs egyetlen helyes érték")


def check_first(solution, stdout):
    """mivel érdemes kezdeni"""
    first = solution.elso.strip().lower() if isinstance(solution.elso, str) else solution.elso
    assert first in ("a", "e"), (
        "elso: olyannal kezdj, amelynek a hibája sokba kerül vagy bajt okoz, és egy délután alatt tesztelhető"
    )
