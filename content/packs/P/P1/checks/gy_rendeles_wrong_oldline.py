szabad_mb = 18500
napi_mb = 1200
szallitas = 10
napok = szabad_mb // napi_mb - szallitas
print("Rendelés legkésőbb:", napok, "nap múlva")
print("Szabad hely akkor:", szabad_mb - napok * napi_mb, "MB")
