def szetvalaszt(mondatok):
    felretett = mondatok[2::3]
    tanito = []
    for mondat in mondatok:
        if mondat not in felretett and mondat not in tanito:
            tanito.append(mondat)
    return tanito, felretett
