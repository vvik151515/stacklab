"""K4 pb-leiras: mi való a README-be."""

# ruff: noqa: F821 - the check runner provides predicted


def check_useful(solution, stdout):
    """ami a használónak kell"""
    predicted("inditas", "igen", "enélkül senki nem tudja elindítani")
    predicted("teszt", "igen", "így győződhet meg róla, hogy jó")
    predicted("korlat", "igen", "így dönthet, számít-e neki")


def check_not_there(solution, stdout):
    """ami nem oda való"""
    predicted("jelszo", "nem", "a Git a törlés után is megőrzi")
    predicted("sor", "nem", "a kód elmondja, és hamar elavul")
    predicted("hely", "nem", "ez a hely csak a te gépeden létezik")
