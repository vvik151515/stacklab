def olcsok(arak, hatar):
    return [ar for ar in arak if ar <= hatar]


def emelt(arak, forint):
    for i in range(len(arak)):
        arak[i] += forint
    return arak
