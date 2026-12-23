"""F3 pb-szerep: egy bájt szerepe a kezdő bitekből."""

# ruff: noqa: F821 - the check runner provides predicted


def check_alone(solution, stdout):
    """01000111"""
    predicted("a", "önálló", "nullával kezdődik")


def check_follow(solution, stdout):
    """10010001"""
    predicted("b", "folytatás", "egyetlen egyes áll az első nulla előtt")


def check_start(solution, stdout):
    """11100010"""
    predicted("c", "eleje", "három egyessel kezdődik: három bájtos karakter")
