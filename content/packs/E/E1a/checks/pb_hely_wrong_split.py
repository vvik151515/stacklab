SZOVEG = r'''Traceback (most recent call last):
  File "verseny.py", line 14, in <module>
    osszesites(csapatok)
  File "verseny.py", line 6, in atlag
    return mean(idok)
  File "…\Lib\statistics.py", line 510, in mean
    raise StatisticsError('mean requires at least one data point')
statistics.StatisticsError: mean requires at least one data point'''


def hely(szoveg):
    talalat = None
    for sor in szoveg.split("\n"):
        if sor.startswith('  File "') and "\\Lib\\" not in sor:
            reszek = sor.split(", ")
            talalat = (reszek[2][3:], int(reszek[1][5:].strip() or 0) if reszek[1][5:].isdecimal() else 0)
    return talalat


print(hely(SZOVEG))
