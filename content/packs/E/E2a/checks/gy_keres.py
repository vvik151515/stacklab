"""E2a gy-keres: egy ellenőrizhető kérés."""

# ruff: noqa: F821 - the check runner provides predicted


def check_shape(solution, stdout):
    """bemenet és kimenet"""
    predicted("bemenet", "B", "a típust és az üres esetet is megmondja")
    predicted("kimenet", "B", "a másik mondatból nem derül ki, milyen szöveg kell")


def check_rules(solution, stdout):
    """határ és tiltás"""
    predicted("hatar", "A", "ki lehet próbálni; az „értelmesen” mindenkinek mást jelent")
    predicted("tiltas", "A", "ki lehet próbálni; a „szép” szót nem")


def check_example(solution, stdout):
    """példa és teszt"""
    predicted("pelda", "B", "a valódi napló más emberek adata, és nincs is rá szükség")
    predicted("esetek", "legalább négy", "üres, 60 perc alatti, pontosan 60 perces és vegyes eset biztosan van")
