def leiras(folytatasok, szo):
    if not folytatasok:
        return "nincs adat"
    osszes = len(folytatasok)
    ennyi = folytatasok.get(szo, 0)
    return f"{ennyi / osszes:.0%} ({osszes} esetből {ennyi})"
