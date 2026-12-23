TITLE = "Hány sor fér még a nézőtérre?"
CHAPTER = "F3"
OBJECTIVES = "F3.o1"

TASK = """
Egy szabadtéri színházban a sorokat az angol ábécé nagybetűi jelölik: A, B, C és így tovább Z-ig. Az üzemeltető utólag új sorokat tesz ki, és táblákat rendel hozzájuk.

Írj egy `sorok(elso, darab)` függvényt, amely az új sorok betűit adja listában: az `elso` betűtől kezdve `darab` egymás utáni betűt. Ha a sorok túlérnének a Z betűn, az eredmény `None`. Akkor is `None`, ha az `elso` nem egyetlen angol nagybetű (például kisbetű, ékezetes betű vagy két betű). A `darab` nem negatív.

A program végén írd ki az eredményt erre: **$elso** betűtől **$darab** sor.
"""
SOLUTION = """
def sorok(elso, darab):
    if len(elso) != 1 or not "A" <= elso <= "Z":
        return None
    utolso = ord(elso) + darab - 1
    if utolso > ord("Z"):
        return None
    return [chr(ord(elso) + lepes) for lepes in range(darab)]


print(sorok("$elso", $darab))
"""
WHY = """
A betűk kódpontjai egymás után jönnek, ezért számolni lehet velük: a következő sor kódja eggyel nagyobb. Az utolsó sor kódja nem `ord(elso) + darab`, hanem eggyel kevesebb, mert az első sor is beleszámít.

A Z után a táblázatban nem betű jön, hanem a `[` jel. A program ezt gond nélkül kiírná, ezért a határt neked kell vizsgálni. Az `Á` is nagybetű, de a kódja 193, jóval a Z után: az `"A" <= elso <= "Z"` feltétel ezt is kizárja.
"""
MISTAKES = [
    (
        "Az utolsó sor kódjánál eggyel többet számoltál: az első betű is beletartozik a darabszámba, ezért a Z-vel végződő sor még jó.",
        """
def sorok(elso, darab):
    if len(elso) != 1 or not "A" <= elso <= "Z":
        return None
    if ord(elso) + darab > ord("Z"):
        return None
    return [chr(ord(elso) + lepes) for lepes in range(darab)]


print(sorok("$elso", $darab))
""",
    ),
    (
        "Nem nézted meg, hogy túlérsz-e a Z-n. A táblázatban utána írásjelek jönnek, azok is megjelennének a táblákon.",
        """
def sorok(elso, darab):
    if len(elso) != 1 or not "A" <= elso <= "Z":
        return None
    return [chr(ord(elso) + lepes) for lepes in range(darab)]


print(sorok("$elso", $darab))
""",
    ),
    (
        "Az ékezetes nagybetűt is elfogadtad, pedig az nem tagja az angol ábécének, és a kódja után nem a következő betű jön.",
        """
def sorok(elso, darab):
    if len(elso) != 1 or elso == elso.lower():
        return None
    if elso <= "Z" and ord(elso) + darab - 1 > ord("Z"):
        return None
    return [chr(ord(elso) + lepes) for lepes in range(darab)]


print(sorok("$elso", $darab))
""",
    ),
]


def make(rng):
    return {"elso": rng.choice("CDEFGHJKLMNP"), "darab": rng.randint(3, 8)}


def cases(rng, v):
    groups = [(v["elso"], v["darab"]), ("A", 26), ("X", 3), ("X", 4), ("Z", 1), ("Z", 2), ("B", 0)]
    groups += [("Á", 2), ("a", 2), ("AB", 1), ("", 1), ("5", 1)]
    return [{"call": f"sorok({first!r}, {count})"} for first, count in groups]
