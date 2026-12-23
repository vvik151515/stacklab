"""P10 pb-kiiras: rendezett CSV szótárakból."""

import csv
import io

# ruff: noqa: F821 - the check runner provides run_with


def _written():
    with open("nyertesek.csv", "rb") as f:
        return f.read().decode("utf-8-sig")


def check_file(solution, stdout):
    """fejléc, oszlopok, sorrend, elválasztó jel"""
    rows = list(csv.reader(io.StringIO(_written(), newline=""), delimiter=";"))
    assert rows, "a nyertesek.csv üres"
    assert rows[0] == ["nev", "varos", "nyeremeny"], f"a fejléc nev, varos, nyeremeny kellene, ez lett: {rows[0]}"
    want = [['Nagy "Bumba" Béla', "Pécs; Kertváros", "20000"], ["Varga Cili", "Eger", "8000"], ["Kiss Anna", "Győr", "5000"]]
    assert rows[1:] == want, f"a sorok {want} kellenének, ez lett: {rows[1:]}"


def check_line_ends(solution, stdout):
    """nincs felesleges sorvége"""
    assert "\r\r" not in _written(), "a sorok végén \\r\\r\\n áll: táblázatkezelőben minden sor után üres sor lenne; nézd meg a megnyitást"


def check_other(solution, stdout):
    """más nyertesekkel"""
    run_with({"nyertesek": [{"varos": "A", "nev": "x", "nyeremeny": 1}, {"nyeremeny": 3, "varos": "B", "nev": "y"}]})
    rows = list(csv.reader(io.StringIO(_written(), newline=""), delimiter=";"))
    assert rows[1:] == [["y", "B", "3"], ["x", "A", "1"]], f"két másik nyertesnél ez lett a fájlban: {rows}"
