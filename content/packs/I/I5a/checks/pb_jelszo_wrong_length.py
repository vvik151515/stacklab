def jo_jelszo(jelszo):
    szamok = sum(1 for jel in jelszo if jel in "0123456789")
    return 8 <= len(jelszo) <= 64 and szamok > 1


print(jo_jelszo("tavasz2027"))
print(jo_jelszo("tavaszi7szel"))
