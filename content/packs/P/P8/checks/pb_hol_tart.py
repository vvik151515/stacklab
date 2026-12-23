"""P8 pb-hol-tart: az olvasási hely útja."""

# ruff: noqa: F821 - the check runner provides predicted


def check_elso(solution, stdout):
    """elso: a readline"""
    predicted("elso", 10, "a readline egy sort ad, és az int elhagyja a sorvége jelet")


def check_tobbi(solution, stdout):
    """tobbi: ami a ciklusnak maradt"""
    predicted("tobbi", 50, "a ciklus onnan indul, ahol a readline megállt")


def check_maradt(solution, stdout):
    """maradt: olvasás a fájl végén"""
    predicted("maradt", '', "a ciklus után hol áll az olvasási hely? Ott a read szöveget ad, nem hibát")


def check_ujra(solution, stdout):
    """ujra: második ciklus"""
    predicted("ujra", 0, "az olvasási hely magától nem megy vissza")
