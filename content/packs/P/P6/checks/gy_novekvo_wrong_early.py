def folyamatosan_no(meresek):
    if len(meresek) < 2:
        return False
    elozo = meresek[0]
    for mostani in meresek[1:]:
        if mostani > elozo:
            return True
        elozo = mostani
    return False
