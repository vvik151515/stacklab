text = (folder.path / "program fajlok" / "kassza.py.txt").read_bytes().decode("latin-1").replace("Ö", "O")
folder.remove("program fajlok/kassza.py.txt")
folder.write("kassza.py", text.replace("{penz}", "{osszeg}"))
