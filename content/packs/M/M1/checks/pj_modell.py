"""M1 pj-modell: a nyelvi modell első változata, csak a kiírtak alapján."""

LOG = [
    "A mentés sikeresen lefutott.",
    "A mentés hibával leállt.",
    "A webszerver sikeresen elindult.",
    "A webszerver hibával leállt.",
    "Az adatbázis sikeresen elindult.",
    "Az adatbázis lassan válaszol.",
]
STDIN = "".join(f"{s}\n" for s in LOG) + "\nírj 3 7\nsikeresen\nbanán\n\n"


def _run(sentences, *requests):
    return run_program("".join(f"{x}\n" for x in (*sentences, "", *requests, "")))  # noqa: F821 - given by the check runner


def _after(out, start):
    """Minden sor, amelyben a kezdet szerepel, a kezdettől a végéig (a kérdés szövege megelőzheti)."""
    return [line[line.index(start) :].strip() for line in out.split("\n") if start in line]


def _expect(out, start, want, told):
    got = _after(out, start)
    assert got == [want], f"{told} után ez a sor kellene: {want!r}, de ez lett: {got}"


def _split(text):
    text = text.lower()
    for mark in ".,!?":
        text = text.replace(mark, f" {mark} ")
    return text.split()


def _written(out):
    """(sorszám, darabok, jelzés) minden kiírt mondatra."""
    found = []
    for line in out.split("\n"):
        for flag in ("[új]", "[másolat]"):
            if line.rstrip().endswith(flag):
                body = line.rstrip()[: -len(flag)].strip()
                number, _, sentence = body.partition(". ")
                found.append((number.split()[-1], sentence.split(), flag))
    return found


def check_totals(solution, stdout):
    """Mondatok, Szókincs, Szópárok"""
    _expect(stdout, "Mondatok:", "Mondatok: 6", "a hat naplómondat")
    _expect(stdout, "Szókincs:", "Szókincs: 13", "a hat naplómondat")
    _expect(stdout, "Szópárok:", "Szópárok: 19", "a hat naplómondat")


def check_marks(solution, stdout):
    """írásjelek: önálló darabok, hiányzó mondatvégnél pont kerül oda"""
    out = _run(["Jó, kész", "Kész? Jó!", "jó, KÉSZ."], "kész", "jó")
    _expect(out, "Mondatok:", "Mondatok: 3", "'Jó, kész', 'Kész? Jó!', 'jó, KÉSZ.'")
    _expect(out, "Szókincs:", "Szókincs: 6", "'Jó, kész', 'Kész? Jó!', 'jó, KÉSZ.'")
    _expect(out, "kész ->", "kész -> . 67% (2), ? 33% (1)", "a 'kész' kérés")
    _expect(out, "jó ->", "jó -> , 67% (2), ! 33% (1)", "a 'jó' kérés")


def check_next(solution, stdout):
    """folytatások: gyakoriság szerint, az utolsó darab számít"""
    _expect(stdout, "sikeresen ->", "sikeresen -> elindult 67% (2), lefutott 33% (1)", "a 'sikeresen' kérés")
    out = _run(LOG, "Tegnap a MENTÉS", "az")
    _expect(out, "mentés ->", "mentés -> sikeresen 50% (1), hibával 50% (1)", "a 'Tegnap a MENTÉS' kérés")
    _expect(out, "az ->", "az -> adatbázis 100% (2)", "az 'az' kérés")


def check_unknown(solution, stdout):
    """Nem tudom: ismeretlen darabra és mondat végére"""
    _expect(stdout, "Nem tudom:", "Nem tudom: banán", "a 'banán' kérés")
    out = _run(LOG, "leállt.", "az")
    _expect(out, "Nem tudom:", "Nem tudom: .", "a 'leállt.' kérés")
    assert _after(out, "az ->"), "a 'Nem tudom' után a program dolgozza fel a következő kérést is"
    for request in ("írj 3", "adj 3 7", "írj sok 7", "írj 3 sok", "írj 3 7 5"):
        last = request.split()[-1]
        _expect(_run(LOG, request), "Nem tudom:", f"Nem tudom: {last}", f"{request!r} nem írást kér, hanem a {last!r} folytatását:")


def check_writing(solution, stdout):
    """írj: kért darabszám, valódi párok, helyes jelzés"""
    known = [["<", *_split(s)] for s in LOG]
    pairs = {p for parts in known for p in zip(parts, parts[1:])}
    got = _written(_run(LOG, "írj 40 11"))
    assert [n for n, _, _ in got] == [str(k) for k in range(1, 41)], f"az 'írj 40 11' után 40 számozott mondat kellene, ez lett: {[n for n, _, _ in got]}"
    for _, parts, flag in got:
        text = " ".join(parts)
        assert all(p in pairs for p in zip(["<", *parts], parts)), f"ebben a mondatban van olyan pár, amely nem szerepelt: {text!r}"
        assert parts[-1] == ".", f"a mondat a pontig tart, de ez jelent meg: {text!r}"
        want = "[másolat]" if ["<", *parts] in known else "[új]"
        assert flag == want, f"{text!r} mellé {want} kellene, de {flag} áll ott"
    assert {f for _, _, f in got} == {"[új]", "[másolat]"}, "40 mondat között másolatnak és újnak is kellene lennie"


def check_weights(solution, stdout):
    """írj: a gyakoriságok arányában sorsol"""
    got = _written(_run(["Nap.", "Nap.", "Nap.", "Nap.", "Eső."], "írj 3000 5"))
    share = sum([parts[0] == "eső" for _, parts, _ in got]) / max(len(got), 1)
    assert abs(share - 0.2) < 0.04, f"négy 'Nap.' és egy 'Eső.' után az eső aránya kb. 0.20 legyen, de 3000 mondatból {share:.2f} lett"


def check_repeat(solution, stdout):
    """írj: ugyanaz a mag ugyanazt írja, egy másik nem"""
    got = [(p, f) for _, p, f in _written(_run(LOG, "írj 12 7", "irj 5 8", "ÍRJ 12 7"))]
    assert len(got) == 29, f"12 + 5 + 12 mondat kellene, de {len(got)} lett"
    assert got[:12] == got[17:], "a 7-es maggal kért 12 mondat másodszor más lett"
    assert got[:5] != got[12:17] or got[:12] != got[5:17], "a 8-as mag ugyanazt adta, mint a 7-es"


def check_length(solution, stdout):
    """írj: legfeljebb 30 darab"""
    long_line = "és " * 200 + "vége."
    lengths = [len(parts) for _, parts, _ in _written(_run([long_line], "írj 60 2"))]
    assert lengths and max(lengths) == 30, f"egy hosszan ismétlődő szövegnél a leghosszabb mondat 30 darab legyen, de {max(lengths or [0])} lett"


def check_empty(solution, stdout):
    """tanítószöveg nélkül sem áll le hibával"""
    try:
        out = _run([], "alma", "írj 2 1")
    except AssertionError:
        raise
    except Exception as exc:
        raise AssertionError(f"tanítómondat nélkül a program leáll: {type(exc).__name__}: {exc}") from None
    _expect(out, "Mondatok:", "Mondatok: 0", "üres tanítószöveg")
    _expect(out, "Nem tudom:", "Nem tudom: alma", "üres tanítószöveg és az 'alma' kérés")
