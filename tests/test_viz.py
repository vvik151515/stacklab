"""Visualisation generators, checked against hand-computed values."""

from __future__ import annotations

import math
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
