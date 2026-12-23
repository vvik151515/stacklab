from datetime import datetime


def idopont(szoveg):
    for alak in ["%Y-%m-%d %H:%M", "%d.%m.%Y %H:%M"]:
        try:
            return datetime.strptime(szoveg, alak)
        except ValueError:
            pass
    raise ValueError("rossz időpont")
