import unicodedata


def betuk(szoveg):
    return "".join(k for k in unicodedata.normalize("NFD", szoveg) if not unicodedata.combining(k))


KOLCSONZESEK = ["Nagy Gábor;Dűne", "Kiss Réka;Rumini", "Kiss Réka;Momo"]


def konyvei(nev, sorok):
    cimek = []
    for sor in sorok:
        olvaso, cim = sor.split(";")
        if betuk(olvaso) == betuk(nev):
            cimek.append(cim)
    return cimek


print(konyvei("Nagy Gábor", KOLCSONZESEK))
print(konyvei("Kiss Réka", KOLCSONZESEK))
