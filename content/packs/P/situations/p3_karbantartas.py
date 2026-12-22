TITLE = "Karbantartási ablak éjfélen át"
CHAPTER = "P3"
OBJECTIVES = "P3.o3 P3.o4 P3.o5"

TASK = """
A rendszert csak éjszaka szabad újraindítani, **$start órától $end óráig**. A $start. óra még beletartozik, a $end. óra már nem. Egy script újraindítás előtt megkérdezi, hány óra van.

A program kérje be az órát, és írja ki:

- `HIBÁS ÓRA`, ha a válasz nem csupa számjegy, vagy nagyobb 23-nál;
- `ÚJRAINDÍTHATÓ`, ha az óra a karbantartási ablakba esik;
- `VÁRNI KELL` minden más órában.
"""
SOLUTION = """
valasz = input("Hány óra van? ").strip()
if not valasz.isdecimal() or int(valasz) > 23:
    print("HIBÁS ÓRA")
elif int(valasz) >= $start or int(valasz) < $end:
    print("ÚJRAINDÍTHATÓ")
else:
    print("VÁRNI KELL")
"""
WHY = """
Az ablak átnyúlik éjfélen, ezért két darabból áll: $start órától éjfélig, illetve éjféltől $end óráig. Az óra akkor jó, ha az egyik **vagy** a másik darabba esik. Olyan óra nincs, amely egyszerre legalább $start és kisebb, mint $end, ezért az `and` itt sosem lehet igaz.

Az első feltétel a rövidzár miatt biztonságos: ha a válasz nem szám, az `or` bal oldala már igaz, és az `int()` le sem fut.
"""
MISTAKES = [
    (
        "Az `and` itt sosem igaz: nincs olyan óra, amely egyszerre $start utáni és $end előtti. Az ablak éjfélen átnyúlik.",
        """
valasz = input().strip()
if not valasz.isdecimal() or int(valasz) > 23:
    print("HIBÁS ÓRA")
elif int(valasz) >= $start and int(valasz) < $end:
    print("ÚJRAINDÍTHATÓ")
else:
    print("VÁRNI KELL")
""",
    ),
    (
        "A záró óra már nem tartozik az ablakba.",
        """
valasz = input().strip()
if not valasz.isdecimal() or int(valasz) > 23:
    print("HIBÁS ÓRA")
elif int(valasz) >= $start or int(valasz) <= $end:
    print("ÚJRAINDÍTHATÓ")
else:
    print("VÁRNI KELL")
""",
    ),
    (
        "A 24 és az annál nagyobb szám nem létező óra, ezt is ki kell szűrni.",
        """
valasz = input().strip()
if not valasz.isdecimal():
    print("HIBÁS ÓRA")
elif int(valasz) >= $start or int(valasz) < $end:
    print("ÚJRAINDÍTHATÓ")
else:
    print("VÁRNI KELL")
""",
    ),
]


def make(rng):
    return {"start": rng.choice([21, 22, 23]), "end": rng.choice([3, 4, 5])}


def cases(rng, v):
    hours = [v["start"], 0, v["end"] - 1, v["end"], rng.randint(9, 16), v["start"] - 1, 23, 24]
    return [{"stdin": str(h)} for h in hours] + [{"stdin": rng.choice(["este", "tíz", "9h"])}, {"stdin": "\n"}]
