text = (folder.path / "program fajlok" / "kassza.py.txt").read_bytes().decode("cp1250")
folder.remove("program fajlok/kassza.py.txt")
folder.write("program fajlok/kassza.py", text.replace("{penz}", "{osszeg}"))
