def egyezik(a, b, tures=0.5):
    if -tures < a - b < tures:
        return True
    else:
        return False
