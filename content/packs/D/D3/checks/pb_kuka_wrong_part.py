from datetime import date


def viszik(nap):
    return nap.isocalendar()[2] % 2 == 0
