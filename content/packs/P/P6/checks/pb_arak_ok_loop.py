def olcsok(arak, hatar):
    eredmeny = []
    for ar in arak:
        if ar <= hatar:
            eredmeny.append(ar)
    return eredmeny


def emelt(arak, forint):
    eredmeny = []
    for ar in arak:
        eredmeny.append(ar + forint)
    return eredmeny
