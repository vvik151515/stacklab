"""F1 pb-kvota: GB-ban megadott kvóta, GiB-ban mért foglaltság."""

# ruff: noqa: F821 - the check runner provides run_with and decides

OPTIONS = ("Belefér", "Túllépte")


def _says(quota, used, want):
    decides(
        run_with({"kvota_gb": quota, "foglalt_gib": used})[1], want, OPTIONS, f"kvóta {quota} GB, foglalt {used} GiB"
    )


def check_shown(solution, stdout):
    """a kiinduló adatok"""
    decides(stdout, "Túllépte", OPTIONS, "kvóta 500 GB, foglalt 470 GiB")


def check_fits(solution, stdout):
    """belefér"""
    _says(500, 465, "Belefér")
    _says(500, 0, "Belefér")


def check_over(solution, stdout):
    """túllépte"""
    _says(500, 466, "Túllépte")
    _says(100, 200, "Túllépte")


def check_exact(solution, stdout):
    """ha pontosan annyi, belefér"""
    _says(2097152, 1953125, "Belefér")
