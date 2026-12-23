def folyamatosan_no(meresek):
    if len(meresek) < 2:
        return False
    for i in range(1, len(meresek)):
        if meresek[i] <= meresek[i - 1]:
            return False
    return True
