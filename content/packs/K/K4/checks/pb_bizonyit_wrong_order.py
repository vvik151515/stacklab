def bizonyit(teszt, regi, uj):
    if teszt(regi) and teszt(uj):
        return "a teszt nem fogja meg a hibát"
    if not teszt(uj):
        return "a javítás nem jó"
    return "bizonyított"


regi = lambda utolso, ma: ma - utolso
uj = lambda utolso, ma: (ma - utolso) % 365
print(bizonyit(lambda f: f(100, 107) == 7, regi, uj))
print(bizonyit(lambda f: f(340, 10) == 35, regi, uj))
