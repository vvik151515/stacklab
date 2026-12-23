from datetime import date


def viszik(nap):
    return ((nap - date(nap.year, 1, 1)).days // 7 + 1) % 2 == 0
