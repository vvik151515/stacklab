text = (folder.path / "program fajlok" / "kassza.py.txt").read_bytes().decode("cp1250")
folder.remove("program fajlok/kassza.py.txt")
(folder.path / "kassza.py").write_bytes(text.replace("{penz}", "{osszeg}").encode("cp1250"))
