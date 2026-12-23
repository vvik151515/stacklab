"""P10 pb-emlek: régi tudás új adatokon."""

# ruff: noqa: F821 - the check runner provides predicted


def check_nested(solution, stdout):
    """a második szín"""
    predicted("masodik_szin", 'kék', 'két lépés: előbb a lista, abból az 1-es sorszámú elem; a számozás nullától indul')


def check_missing(solution, stdout):
    """hiányzó kulcs"""
    predicted("suly", 'KeyError', 'ilyen kulcs nincs a szótárban, és szögletes zárójellel kérdezted; hogy hívják ezt a hibát?')


def check_default(solution, stdout):
    """get alapértékkel"""
    predicted("keszlet", 0, 'a get második értéke akkor jön, ha a kulcs hiányzik')


def check_fields(solution, stdout):
    """mezők száma"""
    predicted("mezok_szama", 3, 'számold meg a pontosvesszőket: eggyel több mező van, mint elválasztó jel, akkor is, ha az utolsó üres')


def check_comma(solution, stdout):
    """tizedesvessző"""
    predicted("szam", 'ValueError', 'az int csak egész számot fogad el; a típus jó (szöveg), az értéke rossz')


def check_bytes(solution, stdout):
    """bájtok száma"""
    predicted("bajtok_szama", 4, 'három betű, de az egyik ékezetes; az hány bájton fér el UTF-8-ban?')
