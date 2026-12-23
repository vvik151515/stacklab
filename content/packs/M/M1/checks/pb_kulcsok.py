"""M1 pb-kulcsok: a környezet kivágása."""

# ruff: noqa: F821 - the check runner provides predicted


def check_slice(solution, stdout):
    """a kulcs és a folytatás"""
    predicted("kulcs", ("a", "lift"), "a 2-es és a 3-as indexű darab")
    predicted("kovetkezo", "megint", "a 4-es indexű darab")


def check_count(solution, stdout):
    """hány pár van a mondatban"""
    predicted("parok", 5, "ahány valódi darab, annyi folytatás")
