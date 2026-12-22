def kihagyja(ut, mintak):
    nev = ut.split("/")[-1]
    for minta in mintak:
        if minta.startswith("*") and nev.endswith(minta[1:]):
            return True
        if minta.endswith("/") and ut.startswith(minta[:-1]):
            return True
        if nev == minta:
            return True
    return False


MINTAK = ["*.log", "naplok/", "jelszo.txt"]
for ut in ["ma.log", "naplok/ma.txt", "titkok/jelszo.txt", "pakolas.py"]:
    print(ut, kihagyja(ut, MINTAK))
