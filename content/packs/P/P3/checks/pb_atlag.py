"""P3 pb-atlag: a védőfeltétel a jó oldalon."""

# ruff: noqa: F821 - the check runner provides decides and run_with
SLOW, FINE = "Lassú a szolgáltatás.", "Nincs lassulás."


def _expect(keresek, ossz_ms, want):
    try:
        _, out = run_with({"keresek": keresek, "ossz_ms": ossz_ms})
    except ZeroDivisionError:
        raise AssertionError(f"{keresek} kérésnél nullával oszt: melyik oldalt számolja ki előbb a Python?") from None
    decides(out, want, (SLOW, FINE), f"{keresek} kérés, összesen {ossz_ms} ms")


def check_no_requests(solution, stdout):
    """kérések nélkül nincs lassulás, és a program nem áll le"""
    _expect(0, 0, FINE)


def check_average(solution, stdout):
    """200 ms-ig rendben, fölötte lassú"""
    _expect(10, 1500, FINE)
    _expect(10, 2000, FINE)
    _expect(10, 2004, SLOW)
    _expect(4, 4000, SLOW)
