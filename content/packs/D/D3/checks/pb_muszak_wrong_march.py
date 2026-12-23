from datetime import datetime


def orak(jott, ment):
    hossz = (ment - jott).total_seconds() / 3600
    if ment.month == 3 and ment.day == 29:
        hossz -= 1
    return hossz
