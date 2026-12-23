szabad_mb = 18500
napi_mb = 1200
szallitasi_ido = 10
napok = szabad_mb // napi_mb
print("Elég még:", napok, "teljes napig")
print("Rendelés legkésőbb:", napok - szallitasi_ido, "nap múlva")
print("Szabad hely akkor:", szabad_mb % napi_mb + szallitasi_ido * napi_mb, "MB")
