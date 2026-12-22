import textwrap


def kijelzo(szoveg, szelesseg):
    rovid = textwrap.shorten(szoveg, szelesseg, placeholder=" …")
    if rovid != "…":
        return rovid
    return szoveg.strip()[: szelesseg - 1] + "…"


print(kijelzo("Leszállás a hátsó ajtónál", 15))
print(kijelzo("Végállomás", 6))
