KOLCSONZESEK = ["Nagy Gábor;Dűne", "Kiss Réka;Rumini", "Kiss Réka;Momo"]


def konyvei(nev, sorok):
    cimek = []
    for sor in sorok:
        olvaso, cim = sor.split(";")
        if olvaso[:6] == nev[:6]:
            cimek.append(cim)
    return cimek


print(konyvei("Nagy Gábor", KOLCSONZESEK))
print(konyvei("Kiss Réka", KOLCSONZESEK))
