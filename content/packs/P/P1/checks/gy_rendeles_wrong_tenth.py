szabad_mb = 18500
napi_mb = 1200
szallitas = 10
napok = szabad_mb // napi_mb
print("Elég még:", napok, "teljes napig")
print("Rendelés legkésőbb:", napok - szallitas, "nap múlva")
print("Szabad hely akkor:", szabad_mb - szallitas * napi_mb, "MB")
