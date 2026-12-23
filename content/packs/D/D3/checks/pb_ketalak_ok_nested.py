from datetime import datetime


def idopont(szoveg):
    try:
        return datetime.strptime(szoveg, "%Y-%m-%d %H:%M")
    except ValueError:
        return datetime.strptime(szoveg, "%d.%m.%Y %H:%M")
