def osszevet(mac, szerver):
    return len(set(mac) & set(szerver)), sorted(set(mac) ^ set(szerver))
