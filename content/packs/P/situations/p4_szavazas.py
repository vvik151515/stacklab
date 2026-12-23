TITLE = "Kézi szavazás összeszámolása"
CHAPTER = "P4"
OBJECTIVES = "P4.o2 P4.o3"

TASK = """
Egy lakógyűlésen cédulákkal szavaznak. Valaki egyenként begépeli, mi áll rajtuk: `i` az igen, `n` a nem. A `$stop` szó jelzi, hogy elfogytak a cédulák.

Ami se nem `i`, se nem `n`, az érvénytelen: megszámoljuk, de a szavazatok közé nem tartozik. A nagybetűs `I` és `N` is érvényes.

A döntéshez legalább **$need érvényes** szavazat kell. Írd ki a két számot, aztán az eredményt, például így:

```
igen: 5, nem: 3, érvénytelen: 1
ELFOGADVA
```

Az eredmény `ELFOGADVA`, ha több az igen, `ELUTASÍTVA`, ha nem több, és `KEVÉS SZAVAZAT`, ha nincs meg a szükséges létszám.
"""
SOLUTION = """
igen = 0
nem = 0
ervenytelen = 0
while True:
    cedula = input().strip().lower()
    if cedula == "$stop":
        break
    if cedula == "i":
        igen += 1
    elif cedula == "n":
        nem += 1
    else:
        ervenytelen += 1
print(f"igen: {igen}, nem: {nem}, érvénytelen: {ervenytelen}")
if igen + nem < $need:
    print("KEVÉS SZAVAZAT")
elif igen > nem:
    print("ELFOGADVA")
else:
    print("ELUTASÍTVA")
"""
WHY = """
Három számláló kell, mind a ciklus előtt. A megállást a beolvasás után azonnal meg kell nézni, különben a záró szó érvénytelen szavazatnak számítana.

A végső döntésnél a létszám vizsgálata kerül előre: ha kevesen szavaztak, mindegy, melyikből van több. Egyenlőségnél nincs több igen, ezért az `ELUTASÍTVA`.
"""
MISTAKES = [
    (
        "Az érvénytelen cédulákat nemnek számoltad. Az `else` ágba minden más kerül, ezért a nemhez külön feltétel kell.",
        """
igen = 0
nem = 0
ervenytelen = 0
while True:
    cedula = input().strip().lower()
    if cedula == "$stop":
        break
    if cedula == "i":
        igen += 1
    else:
        nem += 1
        if cedula != "n":
            ervenytelen += 1
print(f"igen: {igen}, nem: {nem}, érvénytelen: {ervenytelen}")
if igen + nem < $need:
    print("KEVÉS SZAVAZAT")
elif igen > nem:
    print("ELFOGADVA")
else:
    print("ELUTASÍTVA")
""",
    ),
    (
        "A szükséges létszámba az érvénytelen cédulákat is beleszámoltad, pedig csak az érvényesek számítanak.",
        """
igen = 0
nem = 0
ervenytelen = 0
while True:
    cedula = input().strip().lower()
    if cedula == "$stop":
        break
    if cedula == "i":
        igen += 1
    elif cedula == "n":
        nem += 1
    else:
        ervenytelen += 1
print(f"igen: {igen}, nem: {nem}, érvénytelen: {ervenytelen}")
if igen + nem + ervenytelen < $need:
    print("KEVÉS SZAVAZAT")
elif igen > nem:
    print("ELFOGADVA")
else:
    print("ELUTASÍTVA")
""",
    ),
    (
        "Egyenlőségnél elfogadtad a javaslatot. „Több az igen” csak akkor igaz, ha `igen > nem`.",
        """
igen = 0
nem = 0
ervenytelen = 0
while True:
    cedula = input().strip().lower()
    if cedula == "$stop":
        break
    if cedula == "i":
        igen += 1
    elif cedula == "n":
        nem += 1
    else:
        ervenytelen += 1
print(f"igen: {igen}, nem: {nem}, érvénytelen: {ervenytelen}")
if igen + nem < $need:
    print("KEVÉS SZAVAZAT")
elif igen >= nem:
    print("ELFOGADVA")
else:
    print("ELUTASÍTVA")
""",
    ),
]


def make(rng):
    return {"stop": rng.choice(["vége", "stop", "kész"]), "need": rng.randint(4, 9)}


def cases(rng, v):
    def votes(yes, no, bad):
        cards = [rng.choice("iI") for _ in range(yes)] + [rng.choice("nN") for _ in range(no)]
        cards += [rng.choice(["x", "igen is", "?", "-"]) for _ in range(bad)]
        rng.shuffle(cards)
        return {"stdin": "\n".join([*cards, v["stop"]])}

    n = v["need"]
    return [
        votes(n, n - 2, 1),
        votes(n - 1, n + 1, 2),
        votes(n, n, 0),
        votes(n - 3, 2, 3),
        votes(n - 1, 1, 0),
        votes(0, 0, 0),
    ]
