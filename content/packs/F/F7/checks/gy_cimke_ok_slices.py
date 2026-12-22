def kod(cimke):
    if cimke.startswith("SKU-"):
        cimke = cimke[4:]
    if cimke.endswith("-HU"):
        cimke = cimke[:-3]
    return cimke
