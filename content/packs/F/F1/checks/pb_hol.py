"""F1 pb-hol: hol van most az adat."""

# ruff: noqa: F821 - the check runner provides predicted


def check_register(solution, stdout):
    """amivel éppen számol"""
    predicted("osszeadas", "processzor", "számolni csak azzal tud a gép, ami már a regiszterekben van")


def check_unsaved(solution, stdout):
    """a mentetlen levél"""
    predicted("level", "memória", "mi történne vele áramszünetnél?")


def check_file(solution, stdout):
    """a letöltött fájl"""
    predicted("szamla", "háttértár", "kikapcsolás után is megvan, és internet nélkül is megnyílik")


def check_elsewhere(solution, stdout):
    """az ismeretlen oldal"""
    predicted("weboldal", "hálózat", "ezen a gépen még sosem járt")
