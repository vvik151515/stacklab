meret = int(input("Lemez mérete (GB): "))
foglalt = int(input("Foglalt hely (GB): "))
novekedes = int(input("Napi növekedés (%): "))
if novekedes <= 0:
    print("A foglaltság nem nő, a lemez nem telik meg.")
elif foglalt >= meret:
    print("A lemez már tele van.")
else:
    nap = 0
    kuszob_nap = 0
    mar_most = foglalt >= meret * 0.9
    while foglalt < meret and nap < 3650:
        foglalt = foglalt * (1 + novekedes / 100)
        nap += 1
        if kuszob_nap == 0 and foglalt >= meret * 0.9:
            kuszob_nap = nap
    if mar_most:
        print("A foglaltság már most legalább 90%.")
    if foglalt >= meret:
        if not mar_most:
            print(f"A 90%-ot a(z) {kuszob_nap}. napon éri el.")
        print(f"A lemez a(z) {nap}. napon telik meg.")
    else:
        print("Tíz éven belül nem telik meg.")
