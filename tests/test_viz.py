"""Visualisation generators, checked against hand-computed values."""

from __future__ import annotations

import math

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
