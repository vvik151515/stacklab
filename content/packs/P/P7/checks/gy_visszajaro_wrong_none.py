CIMLETEK = [10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5]


def visszajaro(ar, bedobott):
    if bedobott <= ar:
        return None
    marad = bedobott - ar
    darabok = {}
    for cimlet in CIMLETEK:
        if marad >= cimlet:
            darabok[cimlet] = marad // cimlet
            marad = marad % cimlet
    return darabok
