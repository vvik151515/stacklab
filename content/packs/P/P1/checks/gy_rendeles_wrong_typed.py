szabad_mb = 18500
napi_mb = 1200
napok = szabad_mb // napi_mb
print("Elég még:", napok, "teljes napig")
print("Rendelés legkésőbb:", napok - 10, "nap múlva")
print("Szabad hely akkor:", szabad_mb - (napok - 10) * napi_mb, "MB")
