"""F1 pb-koros: körbeforgó ütemezés kézzel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_short(solution, stdout):
    """a levél"""
    predicted("level", 1, "kevesebb idő kell neki, mint egy szelet; ha kész, nem tartja fel a többit")


def check_picture(solution, stdout):
    """a kép"""
    predicted("kep", 5, "levél 1, videó 2, és csak utána jön a kép")


def check_video(solution, stdout):
    """a videó"""
    predicted("video", 7, "az első szelete után a sor végére áll, a kép mögé")
