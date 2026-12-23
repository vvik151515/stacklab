def leiras(folytatasok, szo):
    if szo not in folytatasok:
        return "nincs adat"
    osszes = sum(folytatasok.values())
    return f"{folytatasok[szo] / osszes:.0%} ({osszes} esetből {folytatasok[szo]})"
