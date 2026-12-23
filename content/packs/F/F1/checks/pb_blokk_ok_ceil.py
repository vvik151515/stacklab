import math

BLOKK = 4096


def blokkok(meret):
    return math.ceil(meret / BLOKK)
