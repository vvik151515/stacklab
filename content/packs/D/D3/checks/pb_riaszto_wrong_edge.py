from datetime import datetime, timedelta


def allapot(utolso, most):
    csend = most - utolso
    if csend >= timedelta(hours=2):
        return "RIASZTÁS"
    return "rendben"


most = datetime(2026, 5, 6, 12, 0)
print("web01:", allapot(datetime(2026, 5, 6, 9, 0), most))
print("db01:", allapot(datetime(2026, 5, 5, 11, 0), most))
