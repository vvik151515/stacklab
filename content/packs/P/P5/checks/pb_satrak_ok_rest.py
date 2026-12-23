def satrak(letszam, ferohely=4):
    db = letszam // ferohely
    if letszam % ferohely > 0:
        db += 1
    return db
