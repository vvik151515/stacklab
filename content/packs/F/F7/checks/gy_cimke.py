"""F7 gy-cimke: előtag és utótag, nem karakterhalmaz."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_codes(solution, stdout):
    """csak az előtag és az utótag tűnik el"""
    for label, want in (("SKU-A113-HU", "A113"), ("SKU-USB12-HU", "USB12"), ("SKU-CSUHU-HU", "CSUHU"), ("SKU-K-9-HU", "K-9")):
        _eq(solution.kod(label), want, f"kod({label!r})")


def check_missing_parts(solution, stdout):
    """ami nincs ott, azt nem vágja le"""
    for label, want in (("KUPAK7", "KUPAK7"), ("SKU-KUPAK7", "KUPAK7"), ("USB-UH-HU", "USB-UH")):
        _eq(solution.kod(label), want, f"kod({label!r})")


def check_once(solution, stdout):
    """legfeljebb egyszer vág"""
    _eq(solution.kod("SKU-SKU-1-HU-HU"), "SKU-1-HU", "kod('SKU-SKU-1-HU-HU')")
