szoveg = "9;21;100;35"
meresek = szoveg.split(";")
print("Legnagyobb:", max(meresek, key=lambda mezo: int(mezo)))
