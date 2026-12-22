import textwrap


def kijelzo(szoveg, szelesseg):
    return textwrap.shorten(szoveg, szelesseg, placeholder="…")
