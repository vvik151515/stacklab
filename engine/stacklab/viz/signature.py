"""Which value of a call goes to which parameter: a header and a call, read but never run."""

from __future__ import annotations

import ast
from inspect import Parameter
from typing import Any

from stacklab.viz import the

SOURCE = {"kind": "run", "label": "a Python szabályai szerint; a függvény nem fut le"}
KINDS = {
    Parameter.POSITIONAL_ONLY: "csak hely szerint",
    Parameter.POSITIONAL_OR_KEYWORD: "hely vagy név szerint",
    Parameter.VAR_POSITIONAL: "akárhány érték, hely szerint",
    Parameter.KEYWORD_ONLY: "csak név szerint",
    Parameter.VAR_KEYWORD: "akárhány érték, név szerint",
}


def _parameters(header: str) -> tuple[str, list[Parameter]]:
    function = ast.parse(f"def {header}: pass").body[0]
    if not isinstance(function, ast.FunctionDef):
        raise SyntaxError("not a header")
    a = function.args
    plain: list[tuple[ast.arg, Any]] = [(p, Parameter.POSITIONAL_ONLY) for p in a.posonlyargs]
    plain += [(p, Parameter.POSITIONAL_OR_KEYWORD) for p in a.args]
    defaults: list[ast.expr | None] = [None] * (len(plain) - len(a.defaults)) + list(a.defaults)

    def make(arg: ast.arg, kind: Any, default: ast.expr | None = None) -> Parameter:
        return Parameter(arg.arg, kind, default=Parameter.empty if default is None else ast.unparse(default))

    out = [make(p, kind, default) for (p, kind), default in zip(plain, defaults, strict=True)]
    if a.vararg:
        out.append(make(a.vararg, Parameter.VAR_POSITIONAL))
    out += [make(p, Parameter.KEYWORD_ONLY, d) for p, d in zip(a.kwonlyargs, a.kw_defaults, strict=True)]
    if a.kwarg:
        out.append(make(a.kwarg, Parameter.VAR_KEYWORD))
    return function.name, out


def _bind(params: list[Parameter], call: ast.Call) -> tuple[dict[str, str], str | None]:
    got: dict[str, str] = {}
    by_place = [p for p in params if p.kind in (Parameter.POSITIONAL_ONLY, Parameter.POSITIONAL_OR_KEYWORD)]
    rest = next((p for p in params if p.kind is Parameter.VAR_POSITIONAL), None)
    names = {p.name: p for p in params}
    given = [ast.unparse(value) for value in call.args]
    for param, value in zip(by_place, given, strict=False):
        got[param.name] = value
    extra = given[len(by_place) :]
    if extra and rest:
        got[rest.name] = ", ".join(extra)
    elif extra:
        named = [p.name for p in params if p.kind is Parameter.KEYWORD_ONLY]
        hint = f" A * utániakat ki kell írni névvel, például {named[0]}=…" if named else ""
        return got, f"Hely szerint legfeljebb {len(by_place)} érték adható, de {len(given)} van.{hint}"
    for keyword in call.keywords:
        name, value = str(keyword.arg), ast.unparse(keyword.value)
        known = names.get(name)
        if known is None or known.kind in (Parameter.VAR_POSITIONAL, Parameter.VAR_KEYWORD):
            many = next((p for p in params if p.kind is Parameter.VAR_KEYWORD), None)
            if many is None:
                return got, f"Nincs {name} nevű argumentuma."
            got[many.name] = ", ".join(filter(None, [got.get(many.name), f"{name}={value}"]))
        elif known.kind is Parameter.POSITIONAL_ONLY:
            return got, f"A / előtti {name} csak hely szerint adható meg, névvel nem."
        elif name in got:
            return got, f"Kétszer kapott értéket {the(name)}: egyszer hely szerint, egyszer névvel."
        else:
            got[name] = value
    several = (Parameter.VAR_POSITIONAL, Parameter.VAR_KEYWORD)
    missing = [p.name for p in params if p.default is Parameter.empty and p.kind not in several and p.name not in got]
    return got, f"Hiányzik, pedig kötelező: {', '.join(missing)}." if missing else None


def read(header: str, call: str) -> dict[str, Any]:
    """Every parameter with what it got; ``problem`` says why Python would refuse the call."""
    out: dict[str, Any] = {"source": SOURCE, "params": [], "problem": None, "unclear": None}
    name, params = _parameters(header)
    got: dict[str, str] = {}
    try:
        tree = ast.parse(call.strip(), mode="eval").body
    except (SyntaxError, ValueError):
        out["unclear"] = "Ez még nem teljes hívás: figyelj a zárójelekre, az idézőjelekre és a vesszőkre."
    else:
        starred = isinstance(tree, ast.Call) and (
            any(isinstance(a, ast.Starred) for a in tree.args) or any(k.arg is None for k in tree.keywords)
        )
        if not isinstance(tree, ast.Call) or not isinstance(tree.func, ast.Name) or tree.func.id != name:
            out["unclear"] = f"Egyetlen hívást írj, amely így kezdődik: {name}("
        elif starred:
            out["unclear"] = "Kicsomagolást (csillagot a hívásban) ez az ábra nem kezel."
        else:
            got, out["problem"] = _bind(params, tree)
    for p in params:
        out["params"].append(
            {
                "name": p.name,
                "kind": KINDS[p.kind],
                "default": None if p.default is Parameter.empty else p.default,
                "got": got.get(p.name),
                "many": p.kind in (Parameter.VAR_POSITIONAL, Parameter.VAR_KEYWORD),
            }
        )
    return out
