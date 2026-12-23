def olvas(sorok):
    egyben = b"\n".join(sorok)
    regi = "\ufffd" in egyben.decode("utf-8", errors="replace")
    nev = "cp1250" if regi else "utf-8"
    szovegek = [sor.decode(nev, errors="replace") for sor in sorok]
    return szovegek, list(range(1, len(sorok) + 1)) if regi else []
