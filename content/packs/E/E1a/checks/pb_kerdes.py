"""E1a pb-kerdes: egy segítségkérés részei."""

# ruff: noqa: F821 - the check runner provides predicted


def check_there(solution, stdout):
    """ami benne van"""
    predicted("celja", "megvan", "leírta, hogy időrendet szeretne")
    predicted("legkisebb_pelda", "megvan", "az egysoros program magában is lefut")
    predicted("mit_kapott", "megvan", "a kimenetet szó szerint bemásolta")


def check_missing(solution, stdout):
    """ami hiányzik"""
    predicted("mit_vart", "hiányzik", "a várt sorrendet sehol nem írja le")
    predicted("mit_zart_ki", "hiányzik", "nem írja, mit próbált már")


def check_cause(solution, stdout):
    """az ok"""
    predicted("ok", "szövegként rendez", "a lista elemei idézőjelben vannak, és az 1 karakter megelőzi a 3-at")
