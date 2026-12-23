"""A text measured against a small ABNF grammar (RFC 5234): which rule took which characters, and where it broke."""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any

from stacklab.viz import the

SOURCE = {"kind": "run", "label": "valódi illesztés, jelről jelre"}
CLASSES = {
    "DIGIT": ("0123456789", "egy számjegy"),
    "ALPHA": ("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ", "egy latin betű"),
    "SP": (" ", "egy szóköz"),
}
TOKEN = re.compile(r'\s*("[^"]*"|\d*\*\d*|\d+|[A-Za-z][\w-]*|[()\[\]/])')
MAX_STEPS = 20_000

Node = tuple[Any, ...]
Leaf = tuple[str, int, int]


class GrammarError(ValueError):
    """The rules themselves cannot be read."""


@dataclass
class Parser:
    """One right-hand side: alternatives of sequences of repeated items."""

    name: str
    tokens: list[str]

    def take(self) -> str:
        return self.tokens.pop(0) if self.tokens else ""

    def choice(self) -> Node:
        options = [self.sequence()]
        while self.tokens and self.tokens[0] == "/":
            self.take()
            options.append(self.sequence())
        return ("choice", options) if len(options) > 1 else options[0]

    def sequence(self) -> Node:
        items = []
        while self.tokens and self.tokens[0] not in ("/", ")", "]"):
            items.append(self.item())
        if not items:
            raise GrammarError(f"{self.name}: itt hiányzik valami")
        return ("sequence", items) if len(items) > 1 else items[0]

    def item(self) -> Node:
        piece = self.take()
        if re.fullmatch(r"\d*\*\d*|\d+", piece):
            low, star, high = piece.partition("*")
            least = int(low or 0)
            most = (int(high) if high else None) if star else least
            if not self.tokens:
                raise GrammarError(f"{self.name}: a {piece} után meg kell mondani, miből kell ennyi")
            return ("repeat", least, most, self.item())
        if piece in ("(", "["):
            inside = self.choice()
            if self.take() != {"(": ")", "[": "]"}[piece]:
                raise GrammarError(f"{self.name}: nincs lezárva egy {piece} jel")
            return inside if piece == "(" else ("repeat", 0, 1, inside)
        return ("text", piece[1:-1]) if piece.startswith('"') else ("rule", piece)


def _rules(text: str) -> tuple[list[dict[str, str]], dict[str, Node]]:
    shown, nodes = [], {}
    for line in filter(str.strip, text.splitlines()):
        name, equals, rest = line.partition("=")
        body, _, comment = rest.partition(";")
        name = name.strip()
        if not equals or not re.fullmatch(r"[A-Za-z][\w-]*", name):
            raise GrammarError(f"Egy szabály alakja: név = miből áll. Ezt nem értem: {line.strip()}")
        tokens, at = [], 0
        while body[at:].strip():
            found = TOKEN.match(body, at)
            if not found:
                raise GrammarError(f"{name}: ezt nem értem: {body[at:].strip()}")
            tokens.append(found[1])
            at = found.end()
        parser = Parser(name, tokens)
        nodes[name] = parser.choice()
        if parser.tokens:
            raise GrammarError(f"{name}: fölösleges {parser.tokens[0]} jel")
        shown.append({"name": name, "body": body.strip(), "comment": comment.strip()})
    if not shown:
        raise GrammarError("Legalább egy szabály kell.")
    return shown, nodes


@dataclass
class Matcher:
    text: str
    rules: dict[str, Node]
    far: int = 0
    wanted: list[str] = field(default_factory=list)
    steps: int = 0

    def _miss(self, at: int, what: str) -> None:
        if at > self.far:
            self.far, self.wanted = at, []
        if at == self.far and what not in self.wanted:
            self.wanted.append(what)

    def walk(self, node: Node, at: int, owner: str, depth: int = 0) -> Iterator[tuple[int, list[Leaf]]]:
        """Every way the node can take characters from ``at`` on, the longest first."""
        self.steps += 1
        if self.steps > MAX_STEPS or depth > 60:
            raise GrammarError("Ez a nyelvtan önmagába fut vissza, vagy túl sok lehetőséget enged.")
        kind = node[0]
        if kind == "text":
            end = at + len(node[1])
            if self.text[at:end].lower() == node[1].lower():
                yield end, [(owner, at, end)] if end > at else []
            else:
                self._miss(at, f'"{node[1]}"')
        elif kind == "rule" and node[1] in self.rules:
            yield from self.walk(self.rules[node[1]], at, node[1], depth + 1)
        elif kind == "rule":
            if node[1] not in CLASSES:
                raise GrammarError(f"Sehol nincs megadva {the(node[1])} nevű szabály.")
            chars, label = CLASSES[node[1]]
            if at < len(self.text) and self.text[at] in chars:
                yield at + 1, [(owner, at, at + 1)]
            else:
                self._miss(at, label)
        elif kind == "choice":
            for option in node[1]:
                yield from self.walk(option, at, owner, depth + 1)
        elif kind == "sequence":
            yield from self._row(node[1], at, owner, depth)
        else:
            yield from self._repeat(node, 0, at, owner, depth)

    def _row(self, items: list[Node], at: int, owner: str, depth: int) -> Iterator[tuple[int, list[Leaf]]]:
        if not items:
            yield at, []
            return
        for middle, first in self.walk(items[0], at, owner, depth + 1):
            for end, rest in self._row(items[1:], middle, owner, depth):
                yield end, first + rest

    def _repeat(self, node: Node, done: int, at: int, owner: str, depth: int) -> Iterator[tuple[int, list[Leaf]]]:
        _, least, most, item = node
        if most is None or done < most:
            for middle, first in self.walk(item, at, owner, depth + 1):
                if middle > at:
                    for end, rest in self._repeat(node, done + 1, middle, owner, depth):
                        yield end, first + rest
        if done >= least:
            yield at, []


def _merge(leaves: list[Leaf]) -> list[Leaf]:
    out: list[Leaf] = []
    for name, start, end in leaves:
        if out and out[-1][0] == name and out[-1][2] == start:
            out[-1] = (name, out[-1][1], end)
        else:
            out.append((name, start, end))
    return out


def match(rules: str, text: str) -> dict[str, Any]:
    """The last rule is the goal: the smaller ones are defined before it, as in most RFCs."""
    out: dict[str, Any] = {"source": SOURCE, "rules": [], "parts": [], "ok": False, "error": None}
    try:
        out["rules"], nodes = _rules(rules)
        goal = out["rules"][-1]["name"]
        matcher = Matcher(text, nodes)
        for end, leaves in matcher.walk(("rule", goal), 0, goal):
            if end == len(text):
                out["ok"] = True
                out["parts"] = [{"name": n, "text": text[a:b]} for n, a, b in _merge(leaves)]
                return out
            matcher._miss(end, "a szöveg vége")
    except (GrammarError, RecursionError) as exc:
        out["error"] = str(exc)
        return out
    out["good"], out["bad"], out["wanted"] = text[: matcher.far], text[matcher.far :], matcher.wanted
    return out
