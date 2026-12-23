def szetvalaszt(mondatok):
    tanito = [mondat for hely, mondat in enumerate(mondatok) if hely % 3 != 2]
    felretett = [mondat for mondat in mondatok[2::3] if mondat not in tanito]
    return tanito, felretett
