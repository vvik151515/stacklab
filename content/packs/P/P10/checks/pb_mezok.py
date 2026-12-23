"""P10 pb-mezok: mit ad a csv.reader."""

# ruff: noqa: F821 - the check runner provides predicted


def check_plain(solution, stdout):
    """idézőjel nélküli sor"""
    predicted("elso", ['alma', '120', 'kg'], 'három mező, és mindhárom szöveg: a szám is idézőjelek között áll a listában')


def check_quoted(solution, stdout):
    """vessző az idézőjelek között"""
    predicted("masodik", ['körte, vilmos', '890', 'kg'], 'az idézőjelek közötti vessző nem választ el, és a külső idézőjelek nem részei az értéknek')


def check_empty(solution, stdout):
    """üres mező"""
    predicted("harmadik", ['szilva', '', 'kg'], 'a két vessző között is van egy mező, csak üres')


def check_doubled(solution, stdout):
    """megduplázott idézőjel"""
    predicted("negyedik", ['15"-os monitor', '42000', 'db'], 'a kettőzött idézőjel egyetlen idézőjelet jelent, és nem zárja le a mezőt')
