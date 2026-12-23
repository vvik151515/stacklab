"""Visualisation generators, checked against hand-computed values."""

from __future__ import annotations

import ast
import contextlib
import io
import json
import math
import shlex
import shutil
import subprocess
import sys
from collections.abc import Iterator
from itertools import combinations, product
from pathlib import Path
from typing import Any

import pytest

from stacklab.viz import sampling, tokenizer


def test_softmax_matches_hand_computation() -> None:
    # e^2, e^1, e^0 = 7.389056, 2.718282, 1; sum 11.107338
    probs = sampling.softmax([2.0, 1.0, 0.0])
    assert probs == pytest.approx([0.665241, 0.244728, 0.090031], abs=1e-6)
    assert math.fsum(probs) == pytest.approx(1.0)


def test_temperature_sharpens_and_flattens() -> None:
    tokens, logits = ["a", "b", "c"], [2.0, 1.0, 0.0]
    cold = sampling.sample(tokens, logits, temperature=0.5)["probs"]
    warm = sampling.sample(tokens, logits, temperature=2.0)["probs"]
    base = sampling.softmax(logits)
    assert cold[0] > base[0] > warm[0]
    zero = sampling.sample(tokens, logits, temperature=0)
    assert zero["probs"] == [1.0, 0.0, 0.0]
    assert set(zero["draws"]) == {0}


def test_top_k_and_top_p_filter_then_renormalise() -> None:
    r = sampling.sample(["a", "b", "c", "d"], [2.0, 1.0, 0.5, -1.0], top_k=2)
    assert r["kept"] == [True, True, False, False]
    assert sum(r["final"]) == pytest.approx(1.0)
    p = sampling.sample(["a", "b", "c", "d"], [2.0, 1.0, 0.5, -1.0], top_p=0.8)
    assert p["kept"] == [True, True, False, False]  # 0.61 + 0.22 = 0.83 >= 0.8


def test_seed_makes_draws_repeatable() -> None:
    args = (["a", "b", "c"], [1.0, 1.0, 1.0])
    assert sampling.sample(*args, seed=7)["draws"] == sampling.sample(*args, seed=7)["draws"]
    assert sampling.sample(*args, seed=7)["draws"] != sampling.sample(*args, seed=8)["draws"]


def test_bpe_merges_the_most_frequent_pair_first() -> None:
    # pairs in "low lower lowest": l-o and o-w occur 3 times; ties break alphabetically: ("l", "o")
    t = tokenizer.train("low lower lowest", merges=2)
    assert t["merges"] == [["l", "o"], ["lo", "w"]]
    assert tokenizer.encode("lowly", t["merges"]) == ["low", "l", "y", tokenizer.END]


def test_bpe_stops_when_no_pair_repeats() -> None:
    t = tokenizer.train("abc", merges=5)
    assert t["merges"] == []


def test_jsonscan_follows_the_ascii_quote_rule() -> None:
    from stacklab.viz import jsonscan

    good = jsonscan.scan('{"t": "a „b” c"}')
    assert good["verdict"] == {"ok": True, "value": {"t": "a „b” c"}}
    roles = {c["ch"]: c["role"] for c in good["chars"] if c["ch"] in "„”"}
    assert roles == {"„": "string", "”": "string"}
    # The typographic quote closed with an ASCII quote ends the JSON string early.
    bad = jsonscan.scan('{"t": "a „b" c"}')
    assert bad["verdict"]["ok"] is False
    assert bad["verdict"]["pos"] == 13  # json.loads stops at the space after the early close
    assert [c["role"] for c in bad["chars"]][11] == "close"
    esc = jsonscan.scan('{"t": "a \\"b\\" c"}')
    assert esc["verdict"]["ok"] is True
    assert esc["unclosed"] is False


def test_the_same_bits_give_every_reading() -> None:
    from stacklab.viz import bits

    r = bits.read(200, 8)
    assert (r["bits"], r["sum"], r["hex"]) == ([1, 1, 0, 0, 1, 0, 0, 0], "128 + 64 + 8", "C8")
    assert (r["signed"], r["signed_sum"]) == (-56, "−128 + 64 + 8")
    assert (bits.read(256, 8)["value"], bits.read(0, 8)["sum"]) == (0, "0")
    for value in (0, 1, 127, 128, 255):
        assert bits.read(value, 8)["signed"] == int.from_bytes(bytes([value]), signed=True)


def test_a_mask_shows_the_result_of_the_real_operator() -> None:
    from stacklab.viz import bits

    for op, want in (("&", 0b1000), ("|", 0b1110), ("^", 0b0110)):
        assert bits.read(0b1100, 4, 0b1010, op)["result"]["value"] == want
    assert "result" not in bits.read(12, 4)


def test_a_text_is_taken_apart_and_read_with_another_table() -> None:
    from stacklab.viz import encoding

    r = encoding.show("Győr", "utf-8", "cp1252")
    assert (r["length"], r["size"], r["chars"][2]["code"]) == (4, 5, "U+0151")
    assert [(b["hex"], b["lead"]) for b in r["chars"][2]["bytes"]] == [("C5", 3), ("91", 2)]
    assert (r["read"]["text"], r["read"]["same"], r["read"]["error"]) == ("GyÅ‘r", False, None)
    assert encoding.show("Győr", "utf-8", "utf-8")["read"]["same"]


def test_a_missing_letter_and_an_invalid_byte_are_told_apart() -> None:
    from stacklab.viz import encoding

    lost = encoding.show("ő", "cp1252", "cp1252")
    assert (lost["chars"][0]["lost"], lost["read"]["text"]) == (True, "?")
    broken = encoding.show("Győr", "cp1250", "utf-8")["read"]
    assert "0xf5 in position 2" in broken["error"]
    assert broken["text"] == "Gy\ufffdr"


def test_what_the_screen_does_not_show_is_marked() -> None:
    from stacklab.viz import encoding

    marks = {c["code"]: c["hidden"] for c in encoding.show("e\u0301 \u00a0\u200b")["chars"]}
    assert marks == {"U+0065": False, "U+0301": True, "U+0020": False, "U+00A0": True, "U+200B": True}


LOG = "A mentés sikeresen lefutott.\nA mentés hibával leállt.\nA webszerver sikeresen elindult"


def test_two_true_sentences_give_a_false_one() -> None:
    from stacklab.viz import nextword

    after = nextword.show(LOG, ["a", "mentés", "sikeresen"])
    assert [(o["word"], o["share"], o["from"]) for o in after["options"]] == [
        ("lefutott", 0.5, [1]),
        ("elindult", 0.5, [3]),
    ]
    made_up = nextword.show(LOG, ["a", "mentés", "sikeresen", "elindult", "."])
    assert [s["from"] for s in made_up["steps"]] == [[1, 2, 3], [1, 2], [1], [3], [3]]
    assert (made_up["done"], made_up["same"]) == (True, [])
    assert nextword.show(LOG, ["a", "mentés", "hibával", "leállt", "."])["same"] == [2]


def test_a_longer_context_keeps_to_one_sentence() -> None:
    from stacklab.viz import nextword

    after = nextword.show(LOG, ["a", "mentés", "sikeresen"], context=2)
    assert [o["word"] for o in after["options"]] == ["lefutott"]
    cut = nextword.show(LOG, ["a", "mentés", "sikeresen", "elindult"], context=2)
    assert [s["word"] for s in cut["steps"]] == ["a", "mentés", "sikeresen"]  # that pair was never seen


def test_a_circle_of_words_stops_at_the_limit() -> None:
    from stacklab.viz import nextword

    round_and_round = nextword.show("és az és az", ["és", "az"] * 20)
    assert (len(round_and_round["steps"]), round_and_round["full"]) == (nextword.MAX_WORDS, True)
    assert nextword.show("", [])["options"] == []


DIRS = ["tanulas", "tanulas/tura", "tanulas/tura/regi", "tanulas/zene"]
FILES = {"tanulas/tura/pakolas.py": "3 dolog", "tanulas/tura/hibas.py": "SyntaxError: '(' was never closed"}


def typed(line: str, cwd: str = "tanulas/tura") -> dict[str, Any]:
    from stacklab.viz import terminal

    return terminal.run(DIRS, FILES, cwd, line)


def test_a_path_is_read_step_by_step_from_where_you_stand() -> None:
    r = typed("cd ..\\..\\zene", "tanulas/tura/regi")
    assert [s["at"] for s in r["steps"]] == ["tanulas/tura", "tanulas", "tanulas/zene"]
    assert (r["cwd"], r["output"]) == ("tanulas/zene", "")
    lost = typed("cd ..\\zene", "tanulas/tura/regi")
    assert "tura\\zene' because it does not exist" in lost["output"]
    assert lost["cwd"] == "tanulas/tura/regi"  # a failed step leaves you where you were
    assert typed("cd TURA", "tanulas")["cwd"] == "tanulas/tura"
    assert typed("cd ../../..")["cwd"] == "tanulas/tura"


def test_the_answer_tells_who_speaks() -> None:
    assert typed("pyton pakolas.py")["who"] == "terminal"
    assert typed("python nincs.py")["who"] == "python"
    assert typed("python hibas.py")["who"] == "code"
    ok = typed("python tura/pakolas.py", "tanulas")
    assert (ok["who"], ok["ran"], ok["output"]) == ("program", "tanulas/tura/pakolas.py", "3 dolog")
    assert "accepts argument 'fajlok'" in typed("cd program fajlok")["output"]


def test_the_tree_changes_only_where_the_command_says() -> None:
    made = typed("mkdir kepek")
    assert "tanulas/tura/kepek" in made["dirs"]
    copied = typed('copy pakolas.py "regi/pakolas elso.py"')["files"]
    assert {"tanulas/tura/pakolas.py", "tanulas/tura/regi/pakolas elso.py"} <= set(copied)
    moved = typed("move pakolas.py regi")["files"]
    assert "tanulas/tura/regi/pakolas.py" in moved and "tanulas/tura/pakolas.py" not in moved
    assert "tanulas/tura/uj.py" in typed("ren pakolas.py uj.py")["files"]
    assert typed("mkdir")["dirs"] == sorted(DIRS)
    assert typed("dir -Name")["output"] == "regi\nhibas.py\npakolas.py"


SORTED = "sorted(iterable, /, *, key=None, reverse=False)"


@pytest.mark.parametrize(
    ("header", "call"),
    [
        (SORTED, "sorted([3, 1])"),
        (SORTED, "sorted([3, 1], True)"),
        (SORTED, "sorted([3, 1], reverse=True)"),
        (SORTED, "sorted(iterable=[1])"),
        (SORTED, "sorted()"),
        (SORTED, "sorted([1], rev=True)"),
        ("draw(shape, /, colour='black', *, width=1)", "draw(1, 2, width=3)"),
        ("draw(shape, /, colour='black', *, width=1)", "draw(1, 2, colour=3)"),
        ("show(*objects, sep=' ', end='')", "show(1, 2, 3, sep='-')"),
        ("show(*objects, sep=' ', end='')", "show(1, objects=2)"),
        ("keep(name, **more)", "keep(1, a=2, b=3)"),
        ("keep(name, **more)", "keep(a=2)"),
    ],
)
def test_the_reader_of_a_call_agrees_with_python(header: str, call: str) -> None:
    """The figure never runs the function; Python itself says here whether the call is right."""
    from stacklab.viz import signature

    space: dict[str, Any] = {}
    exec(f"def {header}: return dict(locals())", space)  # noqa: S102 - the headers are written above
    r = signature.read(header, call)
    assert r["unclear"] is None
    try:
        got = eval(call, space)  # noqa: S307 - and so are the calls
    except TypeError:
        assert r["problem"]
        return
    assert r["problem"] is None
    for p in r["params"]:
        if not p["many"]:
            assert eval(p["got"] or p["default"]) == got[p["name"]]  # noqa: S307


def test_an_unfinished_call_is_no_error() -> None:
    from stacklab.viz import signature

    assert "még nem teljes" in signature.read(SORTED, "sorted([1, 2")["unclear"]
    assert "sorted(" in signature.read(SORTED, "print(1)")["unclear"]
    assert signature.read(SORTED, "sorted(*x)")["unclear"]


DATE = """date-fullyear = 4DIGIT
date-month = 2DIGIT ; 01-12
date-mday = 2DIGIT
full-date = date-fullyear "-" date-month "-" date-mday"""


def test_a_grammar_tells_which_rule_took_what() -> None:
    from stacklab.viz import grammar

    r = grammar.match(DATE, "2027-03-05")
    assert [(p["name"], p["text"]) for p in r["parts"]][:3] == [
        ("date-fullyear", "2027"),
        ("full-date", "-"),
        ("date-month", "03"),
    ]
    assert grammar.match(DATE, "2027-02-31")["ok"]  # the shape is right, the day does not exist


def test_a_grammar_tells_where_the_text_broke() -> None:
    from stacklab.viz import grammar

    r = grammar.match(DATE, "2027-3-5")
    assert (r["ok"], r["good"], r["bad"], r["wanted"]) == (False, "2027-3", "-5", ["egy számjegy"])
    alarm = '2DIGIT ":" 2DIGIT [ "!" ]'
    assert grammar.match(f"alarm = {alarm}", "06:30!")["ok"]
    assert grammar.match(f"alarm = {alarm}", "06:30!!")["wanted"] == ["a szöveg vége"]
    choice = 'way = 1*DIGIT ("km" / "m")'
    assert [grammar.match(choice, t)["ok"] for t in ("12km", "5m", "km", "5 m")] == [True, True, False, False]


@pytest.mark.parametrize("rules", ["", "x", "a = b", "a = 2", 'a = "x', 'a = a "x"', 'a = ("x"', 'a = "x" )'])
def test_a_wrong_grammar_is_explained(rules: str) -> None:
    from stacklab.viz import grammar

    r = grammar.match(rules, "xx")
    assert (r["ok"], bool(r["error"])) == (False, True)


@pytest.mark.parametrize(
    ("test", "want"),
    [
        ("n >= 3", [3, 4, 5]),
        ("n > 3", [4, 5]),
        ("2 <= n < 4", [2, 3]),
        ("not n > 2", [1, 2]),
        ("n < 2 or n == 5", [1, 5]),
        ("n % 2 == 0", [2, 4]),
    ],
)
def test_a_number_line_shows_what_the_condition_lets_through(test: str, want: list[int]) -> None:
    from stacklab.viz import numberline

    assert numberline.fits(test, 1, 5)["fits"] == want


@pytest.mark.parametrize("test", ["", "n >", "x > 3", "open('a')", "n.real > 1", "n ** 9 > 1", "n % 0 == 1", "'a' < n"])
def test_a_number_line_takes_only_a_plain_condition(test: str) -> None:
    from stacklab.viz import numberline

    with pytest.raises(ValueError):
        numberline.fits(test, 1, 5)
    with pytest.raises(ValueError):
        numberline.fits("n > 1", 1, 200)


GIT_LINES = """
git status --short
git add a.py
write a.py 2
git status --short
git commit -m "First"
git commit -m "Nothing new"
git add .
git commit -m "Second"
write a.py 3
git add a.py
write a.py 4
git restore a.py
git restore --staged a.py
git restore a.py
write c.py new
git add c.py
git restore --staged c.py
git restore c.py
git add c.py
git commit -m "Third"
git revert --no-edit HEAD~1
git revert --no-edit HEAD
git restore --source=HEAD~1 a.py
git commit -m "Not staged"
git revert --no-edit HEAD
git add a.py
git commit -m "Back"
git revert --no-edit HEAD~3
del b.md
git status --short
git add b.md
git restore --staged b.md
git restore b.md
git restore nincs.py
git add nincs.py
git revert --no-edit HEAD~20
"""


def test_the_model_of_git_does_what_git_does(tmp_path: Path) -> None:
    """The same lines in a real repository: the status, the files and the messages must agree after every one."""
    from stacklab.viz import gitboard

    def git(*args: str) -> subprocess.CompletedProcess[str]:
        name = ["-c", "user.name=T", "-c", "user.email=t@example.com", "-c", "core.autocrlf=false"]
        return subprocess.run(["git", *name, *args], cwd=tmp_path, capture_output=True, encoding="utf-8", check=False)

    git("init", "-b", "main")
    state: dict[str, Any] = {"work": {"a.py": "1", "b.md": "x"}, "index": {}, "commits": []}
    for name, text in state["work"].items():
        (tmp_path / name).write_text(text + "\n", encoding="utf-8")
    refused = 0
    for line in GIT_LINES.split("\n")[1:-1]:
        words = shlex.split(line)
        if words[0] == "write":
            state["work"][words[1]] = words[2]
            (tmp_path / words[1]).write_text(words[2] + "\n", encoding="utf-8")
            continue
        r = gitboard.run(state["work"], state["index"], state["commits"], line)
        if words[0] == "del":
            (tmp_path / words[1]).unlink()
        else:
            real = git(*words[1:])
            assert (real.returncode == 0) == r["ok"], (line, real.stdout, real.stderr, r["output"])
            if not r["ok"] and words[1] == "revert":
                git("revert", "--abort")
        refused += not r["ok"]
        assert git("status", "--short").stdout.rstrip("\n") == r["status"], line
        files = {p.name: p.read_text(encoding="utf-8").strip() for p in tmp_path.iterdir() if p.is_file()}
        assert files == r["work"], line
        messages = git("log", "--format=%s", "--reverse").stdout.splitlines()
        assert messages == [c["message"] for c in r["commits"]], line
        state = {key: r[key] for key in ("work", "index", "commits")}
    assert refused >= 5  # the refusals are compared too


def test_the_model_of_git_says_what_is_lost() -> None:
    from stacklab.viz import gitboard

    first = {"id": "abc1234", "message": "First", "files": {"a.py": "1"}}
    two_hours = gitboard.run({"a.py": "2"}, {"a.py": "1"}, [first], "git restore a.py")
    assert (two_hours["work"], two_hours["lost"]) == ({"a.py": "1"}, ["2"])
    kept = gitboard.run({"a.py": "2"}, {"a.py": "2"}, [first], "git restore --staged a.py")
    assert (kept["index"], kept["lost"]) == ({"a.py": "1"}, [])
    assert "ezeket a parancsokat" in gitboard.run({}, {}, [first], "git reset --hard")["output"]
    assert "idézőjel" in gitboard.run({}, {}, [], 'git commit -m "x')["output"]


def _figures(kind: str) -> list[tuple[str, dict[str, Any]]]:
    """Every figure of this kind in the chapters, with its data."""
    import json
    import re

    out = []
    for path in sorted(Path("content/packs").glob("*/*/chapter.md")):
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(rf":::viz id=(\S+) kind={kind}\n```json\n(.*?)\n```", text, re.S):
            out.append((f"{path.parent.name} {m[1]}", json.loads(m[2])))
    return out


def test_the_edges_of_the_rule_catch_every_broken_program() -> None:
    """Both sides of every limit must be enough, or the figure would teach the wrong thing."""

    def answer(steps: list[list[Any]], at: int) -> str:
        return str([a for start, a in steps if start <= at][-1])

    labs = _figures("caselab")
    assert labs
    for name, lab in labs:
        edges = {n for start, _ in lab["rule"][1:] for n in (start - 1, start)}
        middles = {
            (a + b) // 2
            for a, b in zip([s for s, _ in lab["rule"]], [s for s, _ in lab["rule"][1:]] + [lab["last"]], strict=True)
        }
        assert all(lab["first"] <= n <= lab["last"] for n in edges), name
        for broken in lab["broken"]:
            assert any(answer(lab["rule"], n) != answer(broken["steps"], n) for n in edges), (name, broken["why"])
        missed = [b for b in lab["broken"] if all(answer(lab["rule"], n) == answer(b["steps"], n) for n in middles)]
        assert len(missed) >= 3, f"{name}: the middles catch too much to show the difference"


def test_the_steps_of_a_probe_really_give_what_they_show() -> None:
    """The code shown at the end is run, so the values between the steps are Python's own."""
    from ast import literal_eval

    figures = _figures("probe")
    assert figures
    for name, data in figures:
        for item in data["items"]:
            wrong = right = literal_eval(item["input"])
            faults = [i for i, step in enumerate(item["steps"]) if "want" in step]
            assert len(faults) == 1, name
            for i, step in enumerate(item["steps"]):
                wrong = eval(step["code"], {"x": wrong})  # noqa: S307 - the chapter's own code
                right = eval(item["fixed"] if i in faults else step["code"], {"x": right})  # noqa: S307
                assert repr(wrong) == step["value"], (name, i + 1)
                assert (wrong == right) == (i < faults[0]), (name, i + 1, "the fault must stay visible to the end")
                if i in faults:
                    assert repr(right) == step["want"], name
            assert repr(right) == item["want"], name


def test_a_review_shows_what_the_received_code_really_gives() -> None:
    figures = _figures("review")
    assert figures
    for name, data in figures:
        for item in data["items"]:
            space: dict[str, Any] = {}
            exec("\n".join(item["code"]), space)  # noqa: S102 - the chapter's own code
            for need in item["needs"]:
                assert repr(eval(need["call"], space)) == need["got"], (name, need["call"])  # noqa: S307
                assert (need["got"] == need["want"]) == need["holds"], (name, need["text"])
                assert all(1 <= n <= len(item["code"]) for n in need["lines"]), (name, need["text"])
                assert need["lines"] or not need["holds"], (name, need["text"])
            assert {need["holds"] for need in item["needs"]} == {True, False}, name


def _program(code: list[dict[str, str]], has: set[str]) -> str:
    def there(rule: str) -> bool:
        return all((part[1:] not in has) if part.startswith("!") else (part in has) for part in rule.split("&") if part)

    return "\n".join(line["t"] for line in code if there(line.get("if", ""))) + "\n"


def _orders(pieces: set[str]) -> Iterator[list[set[str]]]:
    """Every way to put the pieces into commits, one after the other."""
    if not pieces:
        yield []
    for size in range(1, len(pieces) + 1):
        for first in combinations(sorted(pieces), size):
            for rest in _orders(pieces - set(first)):
                yield [set(first), *rest]


def test_the_pieces_of_a_history_behave_as_the_figure_says(tmp_path: Path) -> None:
    ((_, data),) = _figures("commits")
    cases = {p["id"]: p["cases"] for p in data["pieces"] if p["kind"] == "teszt"}
    program = {"shape", "feature", "fix"}
    for size in range(4):
        for has in map(set, combinations(sorted(program), size)):
            space: dict[str, Any] = {}
            exec(_program(data["code"], has), space)  # noqa: S102 - the chapter's own code
            green = {
                name: all(space["mai"](dict.fromkeys(space["NOVENYEK"], last), day) == want for last, day, want in rows)
                for name, rows in cases.items()
            }
            assert green == {"net": True, "featureTest": "feature" in has, "fixTest": "fix" in has}, has
    for order in _orders(program):
        at = next(i for i, commit in enumerate(order) if "feature" in commit)
        states = [set[str]().union(*order[:n]) for n in (len(order), at + 1, at)]
        for name, has in zip(("ours", "base", "theirs"), states, strict=True):
            (tmp_path / name).write_text(_program(data["code"], has), encoding="utf-8", newline="\n")
        files = [str(tmp_path / name) for name in ("ours", "base", "theirs")]
        clashes = subprocess.run(["git", "merge-file", "-p", "-q", *files], capture_output=True, check=False).returncode
        shape = next(i for i, commit in enumerate(order) if "shape" in commit)
        fix = next(i for i, commit in enumerate(order) if "fix" in commit)
        assert (clashes > 0) == (shape >= at and (shape > at or fix > at)), order


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_file_figure_does_what_a_real_file_does(tmp_path: Path) -> None:
    """Every order of up to four commands: the values, the refusals, and what is on the disk at that moment."""
    text, add = "tej\nkenyér\n", "alma\n"
    moves = ["open r", "open w", "open a", "read", "readline", "write", "close"]
    orders = [["open r", *rest] for rest in product(moves[3:], repeat=3)]
    orders += [[first, *rest] for first in moves[1:3] for rest in product(moves[3:], repeat=2)]
    orders += [["open w", "close", "open r", "read"], ["open a", "write", "close", "open r", "readline", "read"]]
    script = f"""
import {{ begin, step }} from "{(Path(__file__).resolve().parents[1] / "web/src/filemodel.ts").as_uri()}";
let s = ""; for await (const d of process.stdin) s += d;
const {{ text, add, orders }} = JSON.parse(s);
console.log(JSON.stringify(orders.map((moves) => {{
  let f = begin(text); const seen = [];
  for (const m of moves) {{ f = step(f, m, "lista.txt", add); seen.push([f.log.at(-1).answer, f.disk]); }}
  return seen;
}})));
"""
    job = json.dumps({"text": text, "add": add, "orders": orders})
    node = ["node", "--input-type=module", "-e", script]
    run = subprocess.run(node, input=job, capture_output=True, text=True, encoding="utf-8", check=False)
    assert run.returncode == 0, run.stderr
    path = tmp_path / "lista.txt"
    for moves_, shown in zip(orders, json.loads(run.stdout), strict=True):
        path.write_bytes(text.encode())
        f: Any = None
        for move, (answer, disk) in zip(moves_, shown, strict=True):
            real: Any = ""
            try:
                if move.startswith("open"):
                    f = open(path, move[5:], encoding="utf-8", newline="")  # noqa: SIM115 - closing it is a step of its own
                elif move == "close":
                    f.close()
                else:
                    value = f.write(add) if move == "write" else getattr(f, move)()
                    real = repr(value)
            except ValueError as exc:  # io.UnsupportedOperation is one too
                real = f"{type(exc).__module__}.".replace("builtins.", "") + f"{type(exc).__name__}: {exc}"
            assert (answer, disk) == (real, path.read_bytes().decode()), moves_
        f.close()


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_exception_figure_does_what_python_does(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every fault with every choice of except lines: the output, the error that is left, and the lines that ran."""
    script = f"""
import {{ reached, rows, run }} from "{(Path(__file__).resolve().parents[1] / "web/src/excmodel.ts").as_uri()}";
const kinds = ["", "ValueError", "OSError", "Exception"], all = [];
const faults = ["none", "file", "value", "typo"];
for (const fault of faults) for (const inner of kinds) for (const loop of kinds) for (const main of kinds) {{
  const s = {{ inner, loop, main }}, goals = ["row", "file", "hidden", "honest"].filter((g) => reached(g, fault, s));
  all.push({{ fault, rows: rows(fault), goals, ...run(fault, s) }});
}}
console.log(JSON.stringify(all));
"""
    node = ["node", "--input-type=module", "-e", script]
    done = subprocess.run(node, capture_output=True, text=True, encoding="utf-8", check=False)
    assert done.returncode == 0, done.stderr
    monkeypatch.chdir(tmp_path)
    cases = json.loads(done.stdout)
    assert len(cases) == 256
    for case in cases:
        file = tmp_path / "adatok.txt"
        file.unlink(missing_ok=True)
        if case["fault"] != "file":
            file.write_text("".join(f"{r}\n" for r in case["rows"]), encoding="utf-8")
        ran: set[int] = set()

        def tracer(frame: Any, event: str, _: Any, ran: set[int] = ran) -> Any:
            if frame.f_code.co_filename != "figure.py":
                return None
            if event == "line":
                ran.add(frame.f_lineno)
            return tracer

        out, error, before = io.StringIO(), "", sys.gettrace()
        code = compile("\n".join(line["text"] for line in case["lines"]), "figure.py", "exec")
        sys.settrace(tracer)
        try:
            with contextlib.redirect_stdout(out):
                exec(code, {})  # noqa: S102 - the program comes from the figure
        except Exception as exc:
            error = type(exc).__name__
        finally:
            sys.settrace(before)
        assert (out.getvalue().splitlines(), error) == (case["output"], case["error"]), case
        assert ran == {i for i, line in enumerate(case["lines"], 1) if line["state"] != "skipped"}, case
        assert (case["climb"] == []) == (case["fault"] == "none")
    assert {g for case in cases for g in case["goals"]} == {"row", "file", "hidden", "honest"}


def test_the_clocks_are_changed_twice_a_year() -> None:
    """In the EU at 01:00 UTC, on the last Sunday of March and of October; in New York on other days."""
    from stacklab.viz import clocks

    spring = clocks.frames("2026-03-29T00:30:00", 30, 3, ["Europe/Budapest", "America/New_York"])["frames"]
    assert [f[0]["time"] for f in spring] == ["01:30", "03:00", "03:30"]  # the clock never shows 02:30
    assert [f[0]["offset"] - f[1]["offset"] for f in spring] == [300, 360, 360]
    assert [f[0]["wall"] for f in spring] == [0, 90, 120]  # only 30 and 60 minutes have passed
    autumn = clocks.frames("2026-10-25T00:30:00", 60, 2, ["Europe/Budapest", "Asia/Tokyo"])["frames"]
    assert [(f[0]["text"], f[0]["again"]) for f in autumn] == [
        ("2026-10-25 02:30:00+02:00", False),
        ("2026-10-25 02:30:00+01:00", True),
    ]
    assert (autumn[0][1]["time"], autumn[0][1]["day"]) == ("09:30", "vasárnap")


@pytest.mark.parametrize(
    ("start", "every", "count", "zones"),
    [("tegnap", 30, 5, ["UTC"]), ("2026-01-01", 30, 5, ["Budapest"]), ("2026-01-01", 30, 500, ["UTC"])],
)
def test_the_clocks_refuse_what_they_cannot_show(start: str, every: int, count: int, zones: list[str]) -> None:
    from stacklab.viz import clocks

    with pytest.raises(ValueError):
        clocks.frames(start, every, count, zones)


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_every_goal_of_the_clocks_can_be_reached() -> None:
    from stacklab.core.parse import parse_chapter
    from stacklab.viz import clocks

    root = Path(__file__).resolve().parents[1]
    text = (root / "content" / "packs" / "D" / "D3" / "chapter.md").read_text(encoding="utf-8")
    figure = next(n for n in parse_chapter(text).body.walk() if n.attrs.get("params", {}).get("kind") == "clocks")
    data = json.loads(next(n.text for n in figure.walk() if n.type == "code") or "")
    zones = [p["zone"] for p in data["places"]]
    runs = [clocks.frames(d["start"], data["every"], data["count"], zones)["frames"] for d in data["days"]]
    script = f"""
import {{ lasting, met, offsetText }} from "{(root / "web/src/clockmodel.ts").as_uri()}";
let s = ""; for await (const d of process.stdin) s += d;
const {{ runs, every }} = JSON.parse(s);
const reached = runs.map((f) => [...new Set(f.flatMap((_, at) => met(f, every, at, 0)))].sort());
console.log(JSON.stringify([reached, [90, 60, 0, -60, 5].map(lasting), [330, -240, 0].map(offsetText)]));
"""
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        input=json.dumps({"runs": runs, "every": data["every"]}),
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert run.returncode == 0, run.stderr
    reached, words, offsets = json.loads(run.stdout)
    assert {g["met"] for g in data["goals"]} == set().union(*reached)
    assert reached[0] == ["dates"]  # an ordinary day has no surprise
    assert words == ["1 óra 30 perc", "1 óra", "0 perc", "−1 óra", "5 perc"]
    assert offsets == ["+05:30", "−04:00", "+00:00"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_path_figure_walks_like_python() -> None:
    """Every value of the chapter's data, and one more step from each: the same kind, value or error as in Python."""
    from stacklab.core.parse import parse_chapter

    root = Path(__file__).resolve().parents[1]
    text = (root / "content" / "packs" / "P" / "P10" / "chapter.md").read_text(encoding="utf-8")
    figure = next(n for n in parse_chapter(text).body.walk() if n.attrs.get("params", {}).get("kind") == "jsonpath")
    shown = json.loads(next(n.text for n in figure.walk() if n.type == "code") or "")
    data, name = shown["value"], shown["name"]

    def below(value: Any, at: list[Any]) -> list[list[Any]]:
        inner = value.items() if isinstance(value, dict) else enumerate(value) if isinstance(value, list) else ()
        return [at, *(p for key, v in inner for p in below(v, [*at, key]))]

    paths = below(data, [])
    paths += [[*p, step] for p in paths for step in ("nincs", 0, 1, 99, -1)]
    script = f"""
import {{ met, read, segments, walk, written }} from "{(root / "web/src/pathmodel.ts").as_uri()}";
let s = ""; for await (const d of process.stdin) s += d;
const {{ data, paths, name }} = JSON.parse(s);
const seen = paths.map((p) => {{
  const typed = written(p, name), w = walk(data, read(typed, name), name);
  return [typed, w, met(w)];
}});
const whole = segments(data).map((x) => x.text).join("");
const typed = ["{name}[", "{name}.nev", '["a"][0]'].map((t) => read(t, name));
console.log(JSON.stringify([seen, whole, typed]));
"""
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        input=json.dumps({"data": data, "paths": paths, "name": name}),
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert run.returncode == 0, run.stderr
    seen, whole, typed = json.loads(run.stdout)
    kinds = {dict: "szótár", list: "lista", str: "szöveg", int: "egész szám", float: "tört szám"}
    kinds |= {bool: "igaz vagy hamis", type(None): "None"}
    goals: set[str] = set()
    for expression, walked, met in seen:
        goals.update(met)
        last = walked["places"][-1]
        try:
            value = eval(expression, {name: data})  # noqa: S307 - the expression comes from the figure
        except (KeyError, IndexError, TypeError) as exc:
            assert walked["error"] == f"{type(exc).__name__}: {exc}", expression
        else:
            assert (walked["error"], last["kind"]) == ("", kinds[type(value)]), expression
            if not isinstance(value, dict | list):
                assert ast.literal_eval(last["detail"]) == value, expression
    assert goals == {g["met"] for g in shown["goals"]} == {"deep", "none", "missing", "type"}
    assert json.loads(whole) == data
    assert typed == [None, None, ["a", 0]]
