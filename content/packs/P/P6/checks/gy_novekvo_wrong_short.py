def folyamatosan_no(meresek):
    return all(b > a for a, b in zip(meresek, meresek[1:]))
