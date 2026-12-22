"""P2 pb-vesszo: mértékegység és tizedesvessző."""


def _expect(answer, want):
    _, out = run_with({"valasz": answer})  # noqa: F821 - the check runner provides it
    assert out.strip() == f"Kétszerese: {want} GB", f"{answer!r} esetén {want} kellene, ez jött: {out.strip()!r}"


def check_sample(solution, stdout):
    """a 3,5 GB kétszerese 7.0"""
    _expect(" 3,5 GB ", "7.0")


def check_other(solution, stdout):
    """más válasszal is: 12,25 GB és 40 GB"""
    _expect("12,25 GB", "24.5")
    _expect("40 GB", "80.0")
