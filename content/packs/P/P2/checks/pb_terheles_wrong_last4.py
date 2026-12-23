sor = "web01 uptime=864000 load=0.75"
print(f"Terhelés: {float(sor[-4:]) * 100:.0f}%")
