napok = [8200, 6100, 9400, 12050, 7900, 8000, 3100]
cel = 8000
jo = [nap for nap in napok if nap >= cel]
print("Összesen:", sum(napok))
print("Legjobb:", max(napok))
print("Megvolt:", len(jo), "nap")
print("Mindig megvolt:", "igen" if len(jo) == len(napok) else "nem")
