"""I5a pb-eset: mit tesz a program az adattal."""

# ruff: noqa: F821 - the check runner provides predicted


def check_left_out(solution, stdout):
    """ami kimarad"""
    predicted("telefon_nelkul", "kihagyja", "skipped: átugorja, hiba nélkül")
    predicted("ismetlodo", "kihagyja", "ignored: nem veszi figyelembe")


def check_else(solution, stdout):
    """csere, hiba, változatlan"""
    predicted("nev_nelkul", "mást tesz a helyére", "az instead cserét jelent")
    predicted("ures_fajl", "leáll hibával", "is raised: hibát jelez")
    predicted("jegyzet", "nem nyúl hozzá", "unchanged: ugyanolyan marad, és ott van az eredményben")
