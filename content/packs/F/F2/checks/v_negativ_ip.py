"""F2 v-negativ-ip: előjeles 32 bites számból cím, és vissza."""

import ipaddress


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


ADDRESSES = ("192.168.1.1", "10.0.0.1", "0.0.0.0", "127.255.255.255", "128.0.0.0", "255.255.255.255", "1.2.3.4")


def _signed(address):
    n = int(ipaddress.IPv4Address(address))
    return n - 2**32 if n >= 2**31 else n


def check_address(solution, stdout):
    """ip_cim: az előjeles és az előjel nélküli alakból is"""
    for address in ADDRESSES:
        for number in (_signed(address), int(ipaddress.IPv4Address(address))):
            _eq(solution.ip_cim(number), address, f"ip_cim({number})")


def check_number(solution, stdout):
    """naplo_szam: ahogy a régi rendszer kiírja"""
    for address in ADDRESSES:
        _eq(solution.naplo_szam(address), _signed(address), f"naplo_szam({address!r})")
