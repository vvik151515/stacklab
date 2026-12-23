def percek(ido):
    """Az éjfél óta eltelt percek; nem létező időpontra ValueError."""
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ido}")
    return ora * 60 + perc


def menetido(jarat):
    """Az indulás-érkezés szövegből a menetidő percben."""
    indul, erkezik = jarat.split("-")
    perc = percek(erkezik) - percek(indul)
    if perc < 0:
        perc += 24 * 60
    return perc


assert percek("7:45") == 465
assert menetido("23:30-0:20") == 50

osszes = 0
try:
    with open("jaratok.txt", encoding="utf-8") as f:
        for sor in f:
            jarat = sor.strip()
            if not jarat:
                continue
            try:
                perc = menetido(jarat)
            except ValueError:
                print("Hibás:", jarat)
                continue
            print(f"{jarat}: {perc} perc")
            osszes += perc
except FileNotFoundError:
    raise SystemExit("Nincs jaratok.txt.")
print("Összesen:", osszes, "perc")
