from datetime import date


def viszik(nap):
    return nap.isocalendar().week % 2 == 1
