"""F3 gy-kereso: ékezet nélkül is találó keresés."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

TITLES = ["Árvíztűrő tükörfúrógép", "Őszi kert", "Az öreg halász", "KERTÉSZET kezdőknek"]


def check_key(solution, stdout):
    """kulcs: kisbetű, ékezet nélkül"""
    for text, want in (("Őszi KERT", "oszi kert"), ("ÁRVÍZTŰRŐ", "arvizturo"), ("tükörfúrógép", "tukorfurogep"), ("abc 123", "abc 123"), ("", "")):
        _eq(solution.kulcs(text), want, f"kulcs({text!r})")


def check_decomposed(solution, stdout):
    """kulcs: a bontott ékezet is eltűnik"""
    _eq(solution.kulcs("E\u0301va"), "eva", "kulcs('E\\u0301va')")
    _eq(solution.kulcs("O\u030bri"), "ori", "kulcs('O\\u030bri')")


def check_spaces(solution, stdout):
    """kulcs: rendezett szóközök, láthatatlan jelek nélkül"""
    for text, want in (("  Őszi   KERT ", "oszi kert"), ("Őszi\u00a0kert", "oszi kert"), ("kert\u200b", "kert"), ("ker\u00adtek", "kertek")):
        _eq(solution.kulcs(text), want, f"kulcs({ascii(text)})")


def check_search(solution, stdout):
    """keres: eredeti címek, eredeti sorrendben"""
    for query, want in (
        ("arvizturo", TITLES[:1]),
        ("kert", [TITLES[1], TITLES[3]]),
        ("KÉRT", [TITLES[1], TITLES[3]]),
        ("öreg  halász", [TITLES[2]]),
        ("nincs ilyen", []),
    ):
        _eq(solution.keres(TITLES, query), want, f"keres(címek, {query!r})")


def check_empty(solution, stdout):
    """keres: üres mintára nincs találat"""
    for query in ("", "   ", "\u200b"):
        _eq(solution.keres(TITLES, query), [], f"keres(címek, {ascii(query)})")


def check_untouched(solution, stdout):
    """a címek listája nem változik"""
    titles = list(TITLES)
    solution.keres(titles, "kert")
    assert titles == TITLES, "a kapott lista megváltozott"
