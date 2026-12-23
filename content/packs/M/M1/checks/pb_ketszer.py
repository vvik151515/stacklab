"""M1 pb-ketszer: a bontott és az összevont ékezet ugyanannak a szónak számítson."""

import unicodedata


def _nfc(darabszam):
    return {unicodedata.normalize("NFC", szo): db for szo, db in darabszam.items()}


def _expect(solution, mondatok, want):
    got = solution.szamol(mondatok)
    assert isinstance(got, dict), f"szótárt várunk, de {got!r} lett"
    assert len(got) == len(want), f"szamol({ascii(mondatok)}): {len(want)} különböző darab van, de {ascii(got)} lett"
    assert _nfc(got) == want, f"szamol({ascii(mondatok)}) értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a feladat naplója"""
    naplo = ["mentés kész", "mente\u0301s kész", "mentés leállt", "me\u0301lyalva\u0301s kész"]
    _expect(solution, naplo, {"mentés": 3, "kész": 3, "leállt": 1, "mélyalvás": 1})


def check_other_accents(solution, stdout):
    """más ékezetes betűk, nagybetűvel is"""
    szavak = "ŐRZŐ tűz Őrző TŰZ úr"
    _expect(solution, [szavak, unicodedata.normalize("NFD", szavak)], {"őrző": 4, "tűz": 4, "úr": 2})


def check_different(solution, stdout):
    """az ékezet továbbra is számít: kor és kór két szó"""
    _expect(solution, ["kor kór", "kor"], {"kor": 2, "kór": 1})
    _expect(solution, [], {})
