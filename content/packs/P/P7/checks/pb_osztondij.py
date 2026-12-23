"""P7 pb-osztondij: új mező a lista rekordjaiban."""


def _records(*pairs):
    return [{"nev": name, "atlag": average} for name, average in pairs]


def check_marks(solution, stdout):
    """fölötte, alatta és pontosan a határon"""
    students = _records(("Dóra", 4.9), ("Endre", 4.4), ("Flóra", 4.5))
    solution.jelol(students, 4.5)
    got = [student.get("osztondij") for student in students]
    assert got == [True, False, True], (
        f"a 4.9, 4.4, 4.5 átlagra 4.5-es határnál True, False, True kellene, de {got} lett"
    )


def check_keeps(solution, stdout):
    """a többi mező megmarad"""
    students = _records(("Dóra", 4.9))
    solution.jelol(students, 5.0)
    want = [{"nev": "Dóra", "atlag": 4.9, "osztondij": False}]
    assert students == want, f"a rekordból ennek kellene lennie: {want}, de ez lett: {students}"


def check_real_bools(solution, stdout):
    """logikai érték, nem szöveg"""
    students = _records(("Dóra", 4.9))
    solution.jelol(students, 4.0)
    mark = students[0].get("osztondij")
    assert mark is True, f"a mező értéke True legyen, idézőjel nélkül; most {mark!r}"
