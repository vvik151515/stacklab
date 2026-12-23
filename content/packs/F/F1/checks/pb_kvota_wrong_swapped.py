kvota_gb = 500
foglalt_gib = 470
if foglalt_gib * 1000**3 <= kvota_gb * 1024**3:
    print("Belefér")
else:
    print("Túllépte")
