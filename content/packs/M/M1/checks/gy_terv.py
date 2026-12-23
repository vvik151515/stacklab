"""M1 gy-terv: a leszállóhely jóslásának terve."""

# ruff: noqa: F821 - the check runner provides predicted


def check_model(solution, stdout):
    """mit jósolunk, és miből"""
    predicted("joslat", "leszálló megálló", "ezt akarja a jegyvásárló felület")
    predicted(
        "kulcs",
        "felszálló megálló és napszak",
        "a pontos idő szinte soha nem ismétlődik, napszak nélkül pedig a reggel és a délután összemosódik",
    )


def check_choice(solution, stdout):
    """választás"""
    predicted("valasztas", "a leggyakoribbat", "egyetlen jó ajánlat kell, és az utas ugyanott ugyanazt várja")
    predicted("ismeretlen", "semmit", "adat nélkül minden ajánlat csak találgatás")


def check_measure(solution, stdout):
    """mérés"""
    predicted(
        "meres", "az utolsó, félretett héten", "csak olyan út mutatja meg a jóslás erejét, amelyet a program nem látott"
    )
