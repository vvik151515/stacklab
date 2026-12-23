"""P10 pb-formatum: melyik formátum illik a feladathoz."""

# ruff: noqa: F821 - the check runner provides predicted


def check_bills(solution, stdout):
    """a könyvelő számlái"""
    predicted("szamlak", 'CSV', 'egyforma sorok, és táblázatkezelőben nyitják meg')


def check_backup(solution, stdout):
    """a mentőprogram beállításai"""
    predicted("mentes", 'TOML', 'ember írja, és megjegyzést is szeretne mellé')


def check_game(solution, stdout):
    """a játék állása"""
    predicted("jatek", 'JSON', 'egymásba ágyazott adat, amelyet mindig egészben írsz ki')


def check_gate(solution, stdout):
    """a beléptető kapu"""
    predicted("kapu", 'JSON Lines', 'soha nincs kész; hogyan tennél bele egy új eseményt az egész átírása nélkül?')


def check_goods(solution, stdout):
    """két program termékei"""
    predicted("termekek", 'JSON', 'a rekordoknak nem egyformák a mezői, és lista is van bennük')


def check_weather(solution, stdout):
    """három év hőmérséklete"""
    predicted("homerseklet", 'CSV', 'minden nap ugyanaz a három adat, és adatbázisba megy')
