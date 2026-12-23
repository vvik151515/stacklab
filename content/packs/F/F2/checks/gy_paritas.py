"""F2 gy-paritas: paritásbit, ellenőrzés és véletlen bithiba."""


def _ones(n):
    return bin(n).count("1")


def check_example(solution, stdout):
    """a feladat példája"""
    got = solution.paritassal(0b00000111)
    assert got == 0b000001111, f"paritassal(0b00000111) kettes alakja 000001111 kellene, de {got!r} lett"


def check_packet(solution, stdout):
    """mind a 256 bájt: a bájt felül, a paritásbit legalul"""
    for bajt in range(256):
        want = bajt << 1 | _ones(bajt) % 2
        got = solution.paritassal(bajt)
        assert got == want, f"paritassal({bajt}) értéke {want} ({want:09b}) kellene, de {got!r} lett"


def check_test(solution, stdout):
    """hibatlan: páros számú egyesnél True, páratlannál False"""
    for csomag in range(512):
        want = _ones(csomag) % 2 == 0
        got = solution.hibatlan(csomag)
        assert got is want, f"hibatlan(0b{csomag:09b}) értéke {want} kellene, de {got!r} lett"


def check_noise(solution, stdout):
    """elront: mindig pontosan egy bit fordul meg, és mind a kilenc helyen előfordul"""
    helyek = set()
    for csomag in [0, 0b101010101, 0b111111111]:
        for _ in range(300):
            elteres = csomag ^ solution.elront(csomag)
            assert 0 < elteres < 512 and _ones(elteres) == 1, (
                f"elront(0b{csomag:09b}) és az eredeti között pontosan egy bitnyi eltérés kell a kilencből, "
                f"de ezek a bitek térnek el: {elteres:b}"
            )
            helyek.add(elteres)
    assert len(helyek) == 9, (
        f"900 próbából csak {len(helyek)} különböző helyen fordult meg bit; mind a 9 helyen lehet hiba"
    )


def check_experiment(solution, stdout):
    """a kísérlet két sora: egy hiba mindig kiderül, két egymás utáni mindig átcsúszik"""
    sorok = [line.strip() for line in stdout.splitlines() if line.strip()][-2:]
    want = ["Egy hiba, észrevette: 1000", "Két hiba, átcsúszott: 1000"]
    assert sorok == want, f"a két utolsó sor {want} kellene, de ez jött: {sorok}"
