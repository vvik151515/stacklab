lemez = {}
memoria = {}
levelek = []


def ir(szam, tartalom):
    memoria[szam] = tartalom


def kiurites():
    lemez.update(memoria)


def visszaigazol(szam):
    levelek.append(szam)


def rendel(szam, tartalom):
    ir(szam, tartalom)
    visszaigazol(szam)
    kiurites()
