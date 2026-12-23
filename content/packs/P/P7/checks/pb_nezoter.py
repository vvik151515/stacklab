"""P7 pb-nezoter: összetett kulcs, írás előtt vizsgálat."""


def check_free(solution, stdout):
    """szabad hely"""
    seats = {(1, 1): "Anna"}
    got = solution.foglal(seats, 2, 4, "Dóra")
    assert got is True, f"szabad helynél True kellene, de {got!r} lett"
    assert seats == {(1, 1): "Anna", (2, 4): "Dóra"}, f"a (2, 4) helyen Dóra kellene, a szótár most: {seats}"


def check_taken(solution, stdout):
    """foglalt hely"""
    seats = {(1, 1): "Anna"}
    got = solution.foglal(seats, 1, 1, "Dóra")
    assert got is False, f"foglalt helynél False kellene, de {got!r} lett"
    assert seats == {(1, 1): "Anna"}, f"foglalt helynél semmi ne változzon, a szótár most: {seats}"


def check_order(solution, stdout):
    """a sor és a szék nem cserélhető fel"""
    seats = {(3, 5): "Béla"}
    got = solution.foglal(seats, 5, 3, "Csilla")
    assert got is True and seats == {(3, 5): "Béla", (5, 3): "Csilla"}, (
        f"az 5. sor 3. széke nem a 3. sor 5. széke; a szótár most: {seats}"
    )
