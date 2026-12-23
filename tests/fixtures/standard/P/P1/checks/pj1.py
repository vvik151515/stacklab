"""Fixture project check."""


def check_result(solution, stdout):
    """73.0 a kimenet"""
    assert "73.0" in numbers(stdout), "73.0 kellene"  # noqa: F821 - the check runner provides it


def check_again(solution, stdout):
    """újrafuttatva is"""
    assert run_program() == stdout  # noqa: F821 - the check runner provides it
