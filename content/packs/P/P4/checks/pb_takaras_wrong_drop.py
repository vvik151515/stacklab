szoveg = "HU42-1177"
takart = ""
for karakter in szoveg:
    if karakter.isdecimal():
        takart += "*"
print(takart)
