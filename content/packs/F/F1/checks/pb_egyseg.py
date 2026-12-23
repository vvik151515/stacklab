"""F1 pb-egyseg: szorozni vagy osztani, és mivel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_bits(solution, stdout):
    """bájtból bit"""
    predicted("bajtbol_bit", "* 8", "egy bájt nyolc bit, tehát bitből több van")


def check_line(solution, stdout):
    """Mbit/s-ból MB/s"""
    predicted("mbitbol_mbyte", "/ 8", "nyolc bit kell egyetlen bájthoz, tehát bájtból kevesebb megy át")


def check_binary(solution, stdout):
    """GiB-ból MiB"""
    predicted("gibbol_mib", "* 1024", "az i betű a kettes váltást jelzi, és a MiB a kisebb egység")


def check_decimal(solution, stdout):
    """MB-ból GB"""
    predicted("mbbol_gb", "/ 1000", "nincs benne i betű, és a GB a nagyobb egység")
