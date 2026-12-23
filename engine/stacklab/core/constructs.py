"""Which Python constructs a piece of code uses.

The learning path (``content/syllabus.yaml``) says which chapter teaches each
construct. ``used()`` reads code with the standard ``ast`` module, so the
check "this chapter only uses what was taught before" needs no judgement.

Construct ids:

- syntax, such as ``for``, ``fstring`` or ``slice``;
- ``bi:<name>`` for a built-in name (``bi:print``, ``bi:ValueError``);
- ``meth:<name>`` for a method call (``meth:split``), whatever the object;
- ``mod:<name>`` for an imported module (``mod:json``); its attributes come
  with it.
"""

from __future__ import annotations

import ast
import builtins

BUILTIN_NAMES = frozenset(dir(builtins))

_BINOP = {
    ast.Add: "arith", ast.Sub: "arith", ast.Mult: "arith", ast.Div: "arith",
    ast.FloorDiv: "floordiv-mod", ast.Mod: "floordiv-mod", ast.Pow: "pow",
    ast.BitAnd: "bitwise", ast.BitOr: "bitwise", ast.BitXor: "bitwise",
    ast.LShift: "bitwise", ast.RShift: "bitwise", ast.MatMult: "matmul",
}  # fmt: skip
_NODE = {
    ast.If: "if", ast.IfExp: "ifexp", ast.While: "while", ast.For: "for",
    ast.Break: "break-continue", ast.Continue: "break-continue", ast.Pass: "pass",
    ast.FunctionDef: "def", ast.Return: "def", ast.Lambda: "lambda",
    ast.Global: "global", ast.Nonlocal: "global",
    ast.List: "list", ast.Tuple: "tuple", ast.Dict: "dict", ast.Set: "set",
    ast.ListComp: "comprehension", ast.SetComp: "comprehension", ast.DictComp: "comprehension",
    ast.GeneratorExp: "genexp", ast.Try: "try", ast.Raise: "raise", ast.ClassDef: "class",
    ast.With: "with", ast.Yield: "yield", ast.YieldFrom: "yield",
    ast.AsyncFunctionDef: "async", ast.Await: "async", ast.AsyncFor: "async", ast.AsyncWith: "async",
    ast.Assert: "assert", ast.NamedExpr: "walrus", ast.Match: "match", ast.Delete: "del",
    ast.Starred: "star-expr", ast.AugAssign: "augassign", ast.AnnAssign: "annotations",
    ast.JoinedStr: "fstring", ast.BoolOp: "bool-ops",
}  # fmt: skip


class _Visitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.found: set[str] = set()
        self.defined: set[str] = set()
        self.modules: set[str] = set()

    def generic_visit(self, node: ast.AST) -> None:
        kind = _NODE.get(type(node))
        if kind:
            self.found.add(kind)
        super().generic_visit(node)

    def visit_Constant(self, node: ast.Constant) -> None:
        v = node.value
        if isinstance(v, bool):
            self.found.add("bool")
        elif v is None:
            self.found.add("none")
        elif isinstance(v, int):
            self.found.add("int")
        elif isinstance(v, float):
            self.found.add("float")
        elif isinstance(v, str):
            self.found.add("str")
        elif isinstance(v, bytes):
            self.found.add("bytes")

    def visit_FormattedValue(self, node: ast.FormattedValue) -> None:
        if node.format_spec is not None:
            self.found.add("fstring-format")
        self.generic_visit(node)

    def visit_BinOp(self, node: ast.BinOp) -> None:
        self.found.add(_BINOP.get(type(node.op), "arith"))
        self.generic_visit(node)

    def visit_UnaryOp(self, node: ast.UnaryOp) -> None:
        self.found.add("bool-ops" if isinstance(node.op, ast.Not) else "arith")
        self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        for op in node.ops:
            if isinstance(op, (ast.In, ast.NotIn)):
                self.found.add("in")
            elif isinstance(op, (ast.Is, ast.IsNot)):
                self.found.add("is")
            else:
                self.found.add("compare")
        if len(node.ops) > 1:
            self.found.add("compare-chain")
        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        self.found.add("assign")
        if any(isinstance(t, (ast.Tuple, ast.List)) for t in node.targets):
            self.found.add("unpack")
        self.generic_visit(node)

    def visit_For(self, node: ast.For) -> None:
        if isinstance(node.target, (ast.Tuple, ast.List)):
            self.found.add("unpack")
        if node.orelse:
            self.found.add("loop-else")
        self.generic_visit(node)
        self.found.add("for")

    def visit_While(self, node: ast.While) -> None:
        if node.orelse:
            self.found.add("loop-else")
        self.generic_visit(node)
        self.found.add("while")

    def visit_Try(self, node: ast.Try) -> None:
        if node.finalbody:
            self.found.add("finally")
        if node.orelse:
            self.found.add("try-else")
        self.generic_visit(node)
        self.found.add("try")

    def _function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        self.defined.add(node.name)
        a = node.args
        if a.defaults or a.kw_defaults:
            self.found.add("default-args")
        if a.vararg or a.kwarg:
            self.found.add("star-args")
        if a.kwonlyargs:
            self.found.add("keyword-args")
        if node.decorator_list:
            self.found.add("decorator")
        if node.returns or any(x.annotation for x in [*a.args, *a.kwonlyargs, *a.posonlyargs]):
            self.found.add("annotations")
        for arg in [*a.args, *a.kwonlyargs, *a.posonlyargs, *(x for x in (a.vararg, a.kwarg) if x)]:
            self.defined.add(arg.arg)
            arg.annotation = None  # counted as "annotations"; what is inside is not code that runs
        node.returns = None

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function(node)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function(node)
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self.defined.add(node.name)
        if node.decorator_list:
            self.found.add("decorator")
        self.generic_visit(node)

    def visit_Lambda(self, node: ast.Lambda) -> None:
        for arg in node.args.args:
            self.defined.add(arg.arg)
        self.generic_visit(node)

    def visit_Import(self, node: ast.Import) -> None:
        self.found.add("import")
        for a in node.names:
            top = a.name.split(".")[0]
            self.found.add(f"mod:{top}")
            self.modules.add(a.asname or top)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        self.found.add("import")
        if node.module:
            self.found.add(f"mod:{node.module.split('.')[0]}")
        for a in node.names:
            self.modules.add(a.asname or a.name)

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        self.found.add("annotations")
        self.visit(node.target)
        if node.value is not None:
            self.found.add("assign")
            self.visit(node.value)

    def visit_Subscript(self, node: ast.Subscript) -> None:
        self.found.add("slice" if isinstance(node.slice, ast.Slice) else "index")
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        if node.keywords:
            self.found.add("keyword-args")
        f = node.func
        if isinstance(f, ast.Attribute):
            if not (isinstance(f.value, ast.Name) and f.value.id in self.modules):
                self.found.add(f"meth:{f.attr}")
            self.visit(f.value)
            for x in [*node.args, *node.keywords]:
                self.visit(x)
            return
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute) -> None:
        if not (isinstance(node.value, ast.Name) and node.value.id in self.modules):
            self.found.add("attribute")
        self.generic_visit(node)

    def visit_Name(self, node: ast.Name) -> None:
        if isinstance(node.ctx, ast.Store):
            self.defined.add(node.id)
        elif node.id in BUILTIN_NAMES and node.id not in self.defined and node.id not in self.modules:
            self.found.add(f"bi:{node.id}")

    def visit_ExceptHandler(self, node: ast.ExceptHandler) -> None:
        if node.name:
            self.defined.add(node.name)
        self.generic_visit(node)

    def visit_comprehension(self, node: ast.comprehension) -> None:
        self.visit(node.target)
        if isinstance(node.target, ast.Tuple):
            self.found.add("unpack")
        self.visit(node.iter)
        for c in node.ifs:
            self.visit(c)


def used(code: str) -> set[str]:
    """Constructs the code uses. Raises SyntaxError for code that does not parse."""
    tree = ast.parse(code)
    v = _Visitor()
    # names defined anywhere count as the program's own, so a pre-pass collects them
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            v.defined.add(node.name)
    v.visit(tree)
    return v.found


def first_lines(code: str) -> dict[str, int]:
    """Construct -> the first line that uses it."""
    out: dict[str, int] = {}

    class Located(_Visitor):
        line = 1

        def visit(self, node: ast.AST) -> None:
            before, outer = set(self.found), self.line
            self.line = getattr(node, "lineno", outer)
            super().visit(node)
            for c in self.found - before:  # what a part of the node added is already there, with its own line
                out.setdefault(c, self.line)
            self.line = outer

    tree = ast.parse(code)
    v = Located()
    v.defined.update(
        n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef)
    )
    v.visit(tree)
    return out


# Hungarian names of the syntax constructs, for the reader and the reports.
SYNTAX: dict[str, str] = {
    "int": "egész szám", "float": "lebegőpontos szám", "str": "szöveg (karakterlánc)", "bool": "logikai érték",
    "none": "None", "bytes": "bájtsorozat", "fstring": "f-string", "fstring-format": "formázás az f-stringben",
    "arith": "aritmetikai műveletek", "floordiv-mod": "egészosztás és maradék", "pow": "hatványozás",
    "bitwise": "bitműveletek", "matmul": "mátrixszorzás operátor",
    "compare": "összehasonlítás", "compare-chain": "láncolt összehasonlítás", "bool-ops": "and, or, not",
    "in": "tartalmazás (in)", "is": "azonosság (is)",
    "assign": "értékadás", "augassign": "rövidített értékadás (+=)", "unpack": "kicsomagolás",
    "annotations": "típusjelölés", "star-expr": "csillagos kifejezés",
    "if": "elágazás (if)", "ifexp": "feltételes kifejezés", "while": "while ciklus", "for": "for ciklus",
    "break-continue": "break és continue", "loop-else": "ciklus else ága", "pass": "pass",
    "def": "függvény (def, return)", "default-args": "alapértelmezett paraméter",
    "keyword-args": "kulcsszavas argumentum",
    "star-args": "*args, **kwargs", "lambda": "lambda", "global": "global és nonlocal",
    "index": "indexelés", "slice": "szeletelés", "attribute": "attribútum",
    "list": "lista", "tuple": "tuple", "dict": "szótár", "set": "halmaz",
    "comprehension": "listaértelmezés (comprehension)", "genexp": "generátorkifejezés",
    "try": "kivételkezelés (try/except)", "finally": "finally", "try-else": "try … else", "raise": "kivétel dobása",
    "class": "osztály", "decorator": "dekorátor", "with": "with (környezetkezelő)", "import": "importálás",
    "yield": "generátor (yield)", "async": "async és await", "assert": "assert", "walrus": "rozmár operátor (:=)",
    "match": "mintaillesztés (match)", "del": "del",
}  # fmt: skip


def label(construct: str) -> str:
    """A readable name for a construct id."""
    kind, _, name = construct.partition(":")
    if not name:
        return SYNTAX.get(construct, construct)
    return {"bi": f"{name}()", "meth": f".{name}()", "mod": f"{name} modul"}.get(kind, construct)


def is_known(construct: str) -> bool:
    kind, _, name = construct.partition(":")
    if not name:
        return construct in SYNTAX
    if kind == "bi":
        return name in BUILTIN_NAMES
    return kind in ("meth", "mod") and name.isidentifier()
