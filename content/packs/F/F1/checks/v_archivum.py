"""F1 v-archivum: a két lépés ideje, és a szűk keresztmetszet."""


def _near(got, disk, network, call):
    assert isinstance(got, dict) and {"lemez", "hálózat"} <= set(got), f"{call}: a 'lemez' és a 'hálózat' kulcs kell, ez lett: {got!r}"
    for key, want in (("lemez", disk), ("hálózat", network)):
        assert abs(got[key] - want) < 0.01 * want, f"{call}: a {key} ideje {want} s kellene, de {got[key]!r} lett"


def check_today(solution, stdout):
    """kétmillió kép, 100 Mbit/s: 16 000 s és 320 s"""
    _near(solution.koltozes(2000000, 2000, 100), 16000, 320, "koltozes(2000000, 2000, 100)")


def check_faster_line(solution, stdout):
    """a gyorsabb vonal csak a hálózat idejét csökkenti"""
    _near(solution.koltozes(2000000, 2000, 1000), 16000, 32, "koltozes(2000000, 2000, 1000)")
    _near(solution.koltozes(1000, 5000000, 200), 8, 200, "koltozes(1000, 5000000, 200)")


def check_packed(solution, stdout):
    """egyetlen fájlban: folyamatos olvasás, 50 MB/s"""
    _near(solution.koltozes(2000000, 2000, 100, True), 80.008, 320, "koltozes(2000000, 2000, 100, True)")


def check_small(solution, stdout):
    """kevés adatnál is pontos, kerekítés nélkül"""
    _near(solution.koltozes(10, 1500000, 100, True), 0.308, 1.2, "koltozes(10, 1500000, 100, True)")
    _near(solution.koltozes(1, 2000, 1000), 0.008, 0.000016, "koltozes(1, 2000, 1000)")


def check_bottleneck(solution, stdout):
    """a program megnevezi a szűk keresztmetszetet"""
    assert "lemez" in stdout, "a kiírásból derüljön ki, hogy most a lemez a szűk keresztmetszet"
