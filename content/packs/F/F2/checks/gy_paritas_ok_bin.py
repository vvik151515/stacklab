import random


def paritassal(bajt):
    return bajt * 2 + bin(bajt).count("1") % 2


def hibatlan(csomag):
    return f"{csomag:b}".count("1") % 2 == 0


def elront(csomag):
    return csomag ^ random.choice([1, 2, 4, 8, 16, 32, 64, 128, 256])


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
