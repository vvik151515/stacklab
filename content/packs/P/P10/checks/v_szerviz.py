"""P10 v-szerviz: számlák beállításokkal, hibás munkákkal, hibás alakú fájllal."""

import csv
import io
import json

# ruff: noqa: F821 - the check runner provides ends_with


def _run(munkak, toml=None, **more):
    given = {"munkak.json": munkak if isinstance(munkak, str) else json.dumps(munkak, ensure_ascii=False), **more}
    if toml is not None:
        given["szerviz.toml"] = toml
    return ends_with(given)


def _case(munkak, toml, said, rows):
    out, after, left = _run(munkak, toml)
    where = f"a szerviz.toml: {toml!r}, a munkák: {munkak}"
    assert not left, f"{where}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == said, f"{where}: a képernyőn {said} kellene, ez jött: {got}"
    assert "szamlak.csv" in after, "nem készült el a szamlak.csv"
    text = after["szamlak.csv"].removeprefix("\ufeff")
    assert "\r\r" not in text, "minden sor után üres sor lenne a táblázatkezelőben; nézd meg a megnyitást"
    table = list(csv.reader(io.StringIO(text, newline=""), delimiter=";"))
    assert table == [["vevo", "osszeg"], *rows], f"{where}: a szamlak.csv sorai {rows} kellenének, ez lett: {table}"


def _job(perc, *arak, vevo="A"):
    return {"vevo": vevo, "perc": perc, "alkatreszek": [{"nev": "x", "ar": ar} for ar in arak]}


def check_given(solution, stdout):
    """a mellékelt fájlok"""
    munkak = [_job(45, 1800, 3200, vevo="Kiss Anna"), _job(100, 11500, vevo='Nagy "Bringa" Béla'), {"vevo": "Varga Cili", "perc": "fél óra", "alkatreszek": None}]
    said = ["Ismeretlen beállítás: kedvezmeny.szazlek", "Hibás munka: munkak[2].perc", "2 számla, 30200 Ft"]
    _case(munkak, "oradij = 6600\n[kedvezmeny]\nszazlek = 20\n", said, [["Kiss Anna", "9950"], ['Nagy "Bringa" Béla', "20250"]])


def check_defaults(solution, stdout):
    """nincs beállításfájl, vagy csak egy része van megadva"""
    munkak = [_job(60, 13999), _job(60, 14000), _job(1)]
    _case(munkak, None, ["3 számla, 38099 Ft"], [["A", "19999"], ["A", "18000"], ["A", "100"]])
    _case(munkak, "", ["3 számla, 38099 Ft"], [["A", "19999"], ["A", "18000"], ["A", "100"]])
    _case(munkak, "[kedvezmeny]\nhatar = 6000\n", ["3 számla, 36099 Ft"], [["A", "17999"], ["A", "18000"], ["A", "100"]])
    _case(munkak, "[kedvezmeny]\nszazalek = 25\n", ["3 számla, 35099 Ft"], [["A", "19999"], ["A", "15000"], ["A", "100"]])


def check_parts(solution, stdout):
    """hiányzó, null és üres alkatrészlista"""
    munkak = [{"vevo": "A", "perc": 30}, {"vevo": "B", "perc": 30, "alkatreszek": None}, _job(30, vevo="C")]
    _case(munkak, "oradij = 1001\n", ["3 számla, 1500 Ft"], [["A", "500"], ["B", "500"], ["C", "500"]])


def check_unknown(solution, stdout):
    """ismeretlen kulcsok mindkét szinten, ábécérendben"""
    toml = "zene = true\noradj = 1\n[kedvezmeny]\nhatár_ok = 1\nszazalek = 0\n[adat]\nx = 1\n".replace("határ_ok", "hatarok")
    said = [f"Ismeretlen beállítás: {ut}" for ut in ("adat", "kedvezmeny.hatarok", "oradj", "zene")]
    _case([_job(60)], toml, [*said, "1 számla, 6000 Ft"], [["A", "6000"]])


def check_bad_jobs(solution, stdout):
    """nem pozitív egész perc"""
    munkak = [_job(0), _job(-5), _job(10.5), _job("60"), _job(True), _job(None), {"vevo": "B"}, _job(60)]
    _case(munkak, None, [f"Hibás munka: munkak[{i}].perc" for i in range(7)] + ["1 számla, 6000 Ft"], [["A", "6000"]])
    _case([], None, ["0 számla, 0 Ft"], [])


def check_broken_file(solution, stdout):
    """hibás alak: üzenet a sorral, a régi számlák megmaradnak"""
    old = "vevo;osszeg\nRégi;1\n"
    for text, line in (('[\n  {"vevo": "A", "perc": 5},\n]\n', 3), ("", 1), ('[{"vevo": "A"\n  "perc": 5}]', 2)):
        _, after, left = _run(text, None, **{"szamlak.csv": old})
        assert left.strip().startswith(f"munkak.json, {line}. sor:"), f"{text!r}: az üzenet 'munkak.json, {line}. sor:' kezdetű kellene, ez jött: {left!r}"
        assert after.get("szamlak.csv") == old, "a hibás bemenet miatt a korábbi szamlak.csv is megváltozott"
