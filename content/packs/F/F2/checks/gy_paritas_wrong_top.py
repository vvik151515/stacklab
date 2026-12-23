import random


def paritassal(bajt):
    return (bin(bajt).count("1") % 2) << 8 | bajt


def hibatlan(csomag):
    return bin(csomag).count("1") % 2 == 0


def elront(csomag):
    return csomag ^ (1 << random.randint(0, 8))


csomag = paritassal(0b00000111)
eszrevett = 0
atcsuszott = 0
for _ in range(1000):
    if not hibatlan(elront(csomag)):
        eszrevett += 1
    if hibatlan(elront(elront(csomag))):
        atcsuszott += 1
print("Egy hiba, észrevette:", eszrevett)
print("Két hiba, átcsúszott:", atcsuszott)
