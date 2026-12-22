"""P6 gy-kieses: átfedő időszakok összhossza, percenkénti számlálással összevetve."""


def _slow(outages):
    return sum(1 for minute in range(1440) if any(start <= minute < end for start, end in outages))


def _check(solution, outages, note):
    got = solution.teljes_kieses(list(outages))
    want = _slow(outages)
    assert got == want, f"teljes_kieses({outages}) értéke {want} kellene, de {got!r} lett: {note}"


def check_example(solution, stdout):
    """a feladat példája: 60 perc"""
    _check(solution, [(600, 630), (620, 650), (700, 710)], "a 620 és 630 közötti percek csak egyszer számítanak")


def check_empty(solution, stdout):
    """nincs kiesés: 0"""
    _check(solution, [], "üres listára 0 az eredmény")


def check_separate(solution, stdout):
    """különálló és éppen összeérő kiesések"""
    _check(solution, [(0, 10), (20, 25)], "a különálló idők összeadódnak")
    _check(solution, [(100, 110), (110, 130)], "az összeérő kiesések között nincs közös perc")


def check_unsorted(solution, stdout):
    """tetszőleges sorrendben jöhetnek"""
    _check(solution, [(700, 710), (620, 650), (600, 630)], "a párok nem mindig időrendben jönnek")


def check_contained(solution, stdout):
    """egy hosszú kiesésben lévő rövid nem számít külön"""
    _check(solution, [(100, 200), (120, 130), (180, 220)], "a rövid kiesés vége nem húzhatja vissza a határt")
    _check(solution, [(5, 50), (5, 50), (5, 20)], "ugyanazt a kiesést többen is jelenthetik")


def check_many(solution, stdout):
    """sok véletlen kiesésnél is egyezik a percenkénti számlálással"""
    import random

    rng = random.Random(6)
    for _ in range(40):
        outages = []
        for _ in range(rng.randint(1, 7)):
            start = rng.randint(0, 300)
            outages.append((start, start + rng.randint(1, 80)))
        _check(solution, outages, "rajzold fel ezt az esetet egy vonalra")


def check_untouched(solution, stdout):
    """a kapott lista változatlan marad"""
    data = [(700, 710), (600, 630)]
    solution.teljes_kieses(data)
    assert data == [(700, 710), (600, 630)], "a függvény a hívó listáját is átrendezte: sorted kell, nem sort"
