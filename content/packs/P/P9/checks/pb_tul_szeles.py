"""P9 pb-tul-szeles: szűk hibakezelés, és az elírás javítása."""

import ast
import os

# ruff: noqa: F821 - the check runner provides with_files and numbers


def _tree():
    with open(os.path.join(os.path.dirname(__file__), "solution.py"), encoding="utf-8") as f:
        return ast.parse(f.read())


def _case(text, best, skipped):
    out, _ = with_files({"idok.txt": text})
    rows = {line.partition(":")[0].strip(): line for line in out.splitlines()}
    for title, want in (("Legjobb idő", best), ("Kihagyott sorok", skipped)):
        assert title in rows, f"hiányzik a '{title}:' kezdetű sor; ez jött: {out!r}"
        assert numbers(rows[title]) == [str(want)], f"{text!r}: {title} {want} kellene, ez jött: {rows[title]!r}"


def check_given(solution, stdout):
    """a mellékelt négy sor"""
    _case("61\n58\nfeladta\n64\n", 58, 1)


def check_others(solution, stdout):
    """más sorok"""
    _case("90\n80\n70\n", 70, 0)
    _case("-\n70\nx\n80\n70\n", 70, 2)


def check_narrow(solution, stdout):
    """a hibakezelés megnevezi, mire számít"""
    for node in ast.walk(_tree()):
        if isinstance(node, ast.ExceptHandler):
            names = {n.id for n in ast.walk(node.type) if isinstance(n, ast.Name)} if node.type else set()
            assert names and not names & {"Exception", "BaseException", "NameError"}, (
                "az except ág még mindig programozási hibát is elkap; nevezd meg azt a típust, amelyet az int ad rossz szövegre"
            )
