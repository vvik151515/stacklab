"""D1 pb-hiba: melyik réteg üzenete ez?"""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_command(solution, stdout):
    """elgépelt parancs"""
    text = "git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program."
    _eq(solution.hol_a_baj(text), "parancs", "az 'is not recognized' üzenet")


def check_path(solution, stdout):
    """rossz útvonal"""
    text = "python.exe: can't open file 'bolt.py': [Errno 2] No such file or directory"
    _eq(solution.hol_a_baj(text), "útvonal", "a 'No such file or directory' üzenet")


def check_program(solution, stdout):
    """minden más a program hibája"""
    for text in ("NameError: name 'ar' is not defined", "ZeroDivisionError: division by zero"):
        _eq(solution.hol_a_baj(text), "program", f"a {text!r} üzenet")
