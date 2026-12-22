def darabol(mondat):
    mondat = mondat.lower()
    for jel in ".,!?:":
        mondat = mondat.replace(jel, f" {jel} ")
    return mondat.split()


print(darabol("Figyelem: a lemez 95%-on áll."))
