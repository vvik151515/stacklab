"""E1a pb-nyom: egy visszakövetés elolvasása."""

# ruff: noqa: F821 - the check runner provides predicted


def check_place(solution, stdout):
    """a hely"""
    predicted("megallt", "tetel", "a legalsó hely mondja meg, hol állt meg")
    predicted("hivta", "nyugta", "közvetlenül fölötte áll, honnan hívták")


def check_data(solution, stdout):
    """az adat"""
    predicted("adat", "körte", "a split után csak egyetlen darab van, tehát nincs 1-es sorszámú")
    predicted("szilva", "nem", "a program a körténél leállt, a lista többi eleme nem került sorra")
