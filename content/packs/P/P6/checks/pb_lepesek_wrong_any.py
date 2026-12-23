napok = [8200, 6100, 9400, 12050, 7900, 8000, 3100]
cel = 8000
print("Összesen:", sum(napok))
print("Legjobb:", max(napok))
print("Megvolt:", sum(1 for nap in napok if nap >= cel), "nap")
print("Mindig megvolt:", "igen" if any(nap >= cel for nap in napok) else "nem")
