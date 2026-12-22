SZAMJEGY = "0123456789"

def minosit(cimke):
    """A Locker Label Format 1.2 szerint: rendben, figyelmeztetés vagy hibás."""
    torzs, _, _ = cimke, "", ""
    reszek = torzs.split("-")
    if len(reszek) != 3:
        return "hibás"
    epulet, emelet, szam = reszek
    if len(epulet) != 1 or epulet not in "ABCDEF":
        return "hibás"
    if len(emelet) != 1 or emelet not in SZAMJEGY:
        return "hibás"
    if not 1 <= len(szam) <= 3 or not all(jel in SZAMJEGY for jel in szam):
        return "hibás"
    if szam.startswith("0"):
        return "figyelmeztetés"
    return "rendben"

for cimke in ["B-2-17", "B-2-017", "b-2-17", "B-12-7", "B-2-", "B-2-17 rossz-zár"]:
    print(cimke, "|", minosit(cimke))
