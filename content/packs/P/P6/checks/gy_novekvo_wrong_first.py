def folyamatosan_no(meresek):
    if len(meresek) < 2:
        return False
    elso = meresek[0]
    for mostani in meresek[1:]:
        if mostani <= elso:
            return False
    return True
