BLOKK = 4096


def blokkok(meret):
    if meret == 0:
        return 0
    return meret // BLOKK + 1
