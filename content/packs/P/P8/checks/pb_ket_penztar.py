"""P8 pb-ket-penztar: két működő program, új esettel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_a_lines(solution, stdout):
    """új sorok az A programban"""
    predicted("uj_sorok_a", 2, "egy új ág a feltételből és az alatta álló számításból áll; számold meg egy meglévő ágon")


def check_b_lines(solution, stdout):
    """új sorok a B programban"""
    predicted("uj_sorok_b", 0, "hol van a B programban a típusok listája? Oda elég beírni valamit, vagy új sor is kell?")


def check_silent(solution, stdout):
    """melyik ad csendben rosszat"""
    predicted("csendben_rossz", "A", "kövesd a gyerek;1800 sort: melyik programban fut tovább minden, mintha nem is lett volna?")


def check_error(solution, stdout):
    """mivel áll le a másik"""
    predicted("masik_hibaja", "KeyError", "a szótárból olyan kulcsot kér, amely nincs benne; ennek saját hibatípusa van")


def check_reads(solution, stdout):
    """hányszor olvasnak"""
    predicted("kevesebb_olvasas", "egyforma", "számold meg mindkettőben, hány open és hány for sor in f van")
