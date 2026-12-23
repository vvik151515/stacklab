"""Word export with python-docx, built from the same AST as the web reader.

Interactive elements keep their written description in Word and say that
they can be tried in the web reader. ``tests/test_export.py`` checks that every
piece of text in the AST appears in the document, in order.
"""

from __future__ import annotations

import io
import re
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph

INK = RGBColor(0x1E, 0x24, 0x2B)
BLUE = RGBColor(0x2B, 0x44, 0xA8)
GREY = RGBColor(0x5B, 0x66, 0x70)

LABELS = {
    "prereq": "Előismeret",
    "concept": "Fogalom",
    "worked": "Kidolgozott feladat: a gondolkodás menete",
    "claim": "Állítás",
    "figure": "Ábra",
    "viz": "Interaktív ábra",
    "walkthrough": "Lépésenként",
    "trace": "Követőtábla",
    "compare": "Két működő program",
    "explain": "Soronként",
    "exercise": "Feladat",
    "hint": "Segítség",
    "solution": "Megoldás",
    "prediction": "Jóslás",
    "practice": "A gyakorlatban",
    "case": "Eset",
    "alternatives": "Alternatívák",
    "misconception": "Tévhit",
    "check": "Ellenőrző kérdés",
    "exam": "Vizsgafeladat",
    "project": "Projekt",
    "summary": "Összefoglalás",
    "scenario": "Hibakeresési helyzet",
    "code-ref": "Kód a projektből",
}
INTERACTIVE = {"viz", "walkthrough", "prediction"}
BOX_FILL = {"misconception": "FBEDEC", "solution": "EEF3EE", "hint": "F1F3F8", "summary": "EEF1FA"}


def _shade(paragraph: Paragraph, fill: str) -> None:
    ppr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def _left_border(paragraph: Paragraph, color: str = "2B44A8") -> None:
    ppr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    for k, v in {"w:val": "single", "w:sz": "18", "w:space": "8", "w:color": color}.items():
        left.set(qn(k), v)
    borders.append(left)
    ppr.append(borders)


class Writer:
    def __init__(self, data: dict[str, Any], chapter_dir: Path) -> None:
        self.data = data
        self.dir = chapter_dir
        self.doc = Document()
        self._styles()
        self.box: str | None = None
        self.section = 0

    def _styles(self) -> None:
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = "Cambria"
        normal.font.size = Pt(11)
        normal.font.color.rgb = INK
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.2
        for level, size in ((1, 22), (2, 16), (3, 13)):
            st = styles[f"Heading {level}"]
            st.font.name = "Calibri"
            st.font.size = Pt(size)
            st.font.bold = True
            st.font.color.rgb = INK
            st.paragraph_format.space_before = Pt(18 if level < 3 else 12)
            st.paragraph_format.space_after = Pt(6)
            st.paragraph_format.keep_with_next = True
        for section in self.doc.sections:
            section.left_margin = section.right_margin = Cm(2.3)

    # --- inline -----------------------------------------------------------------

    def inline(self, p: Paragraph, nodes: list[dict[str, Any]], bold: bool = False, italic: bool = False) -> None:
        for n in nodes:
            t = n["type"]
            if t == "text":
                r = p.add_run(n.get("text") or "")
                r.bold, r.italic = bold or None, italic or None
            elif t == "strong":
                self.inline(p, n.get("children", []), True, italic)
            elif t == "emphasis":
                self.inline(p, n.get("children", []), bold, True)
            elif t == "inline_code":
                r = p.add_run(n.get("text") or "")
                r.font.name = "Consolas"
                r.font.size = Pt(10)
            elif t == "term":
                r = p.add_run(n.get("text") or "")
                r.font.color.rgb = BLUE
                r.bold, r.italic = bold or None, italic or None
            elif t == "link":
                self.inline(p, n.get("children", []), bold, italic)
                href = n["attrs"].get("href", "")
                if href.startswith("http"):
                    r = p.add_run(f" ({href})")
                    r.font.color.rgb = GREY
                    r.font.size = Pt(9)
            elif t in ("softbreak",):
                p.add_run(" ")
            elif t == "hardbreak":
                p.add_run().add_break()
            elif t == "image":
                p.add_run(f"[kép: {n.get('text') or ''}]")
            else:
                self.inline(p, n.get("children", []), bold, italic)

    def para(self, style: str | None = None) -> Paragraph:
        p = self.doc.add_paragraph(style=style)
        if self.box:
            _left_border(p, "B3261E" if self.box == "misconception" else "2B44A8")
            if self.box in BOX_FILL:
                _shade(p, BOX_FILL[self.box])
        return p

    # --- blocks -----------------------------------------------------------------

    def blocks(self, nodes: list[dict[str, Any]], list_style: str | None = None) -> None:
        for n in nodes:
            self.block(n, list_style)

    def block(self, n: dict[str, Any], list_style: str | None = None) -> None:
        t = n["type"]
        kids = n.get("children", [])
        if t == "heading":
            level = min(int(n["attrs"]["level"]), 3)
            h = self.doc.add_heading(level=level)
            if level == 2:  # numbered like the reader, so "see part 8" works on paper too
                self.section += 1
                h.add_run(f"{self.section}. ")
            self.inline(h, kids)
        elif t == "paragraph":
            p = self.para(list_style)
            self.inline(p, kids)
        elif t in ("bullet_list", "ordered_list"):
            style = "List Bullet" if t == "bullet_list" else "List Number"
            for item in kids:
                self.list_item(item, style)
        elif t == "code":
            self.code(n)
        elif t == "table":
            self.table(n)
        elif t == "directive":
            self.directive(n)
        elif t == "blockquote":
            self.blocks(kids)
        elif t == "thematic_break":
            self.doc.add_paragraph().paragraph_format.space_after = Pt(12)
        else:
            self.blocks(kids)

    def list_item(self, item: dict[str, Any], style: str) -> None:
        first = True
        for child in item.get("children", []):
            if child["type"] == "paragraph" and first:
                p = self.para(style)
                self.inline(p, child.get("children", []))
                first = False
            else:
                self.block(child)

    def code(self, n: dict[str, Any]) -> None:
        params = n["attrs"].get("params", {})
        label = {"output": "Várt kimenet", "stdin": "Bemenet (amit a program beolvas)", "terminal": "Terminál"}.get(
            n["attrs"].get("lang", ""), ""
        )
        if n["attrs"].get("lang") == "file":
            label = f"{'A futás után' if params.get('after') else 'Fájl'}: {params.get('name', '')}"
        elif params.get("starter"):
            label = "Kiinduló kód"
        elif params.get("solves"):
            label = f"Egy másik jó út: {params['alt']}" if params.get("alt") else "Mintamegoldás"
        elif not label:
            label = self.data.get("names", {}).get(params.get("id"), "")
        if label:
            cap = self.para()
            r = cap.add_run(label)
            r.font.size, r.font.color.rgb, r.bold = Pt(9), GREY, True
        p = self.doc.add_paragraph()
        _shade(p, "F2F4F2")
        p.paragraph_format.space_after = Pt(8)
        lines = (n.get("text") or "").rstrip("\n").split("\n")
        for i, line in enumerate(lines):
            r = p.add_run(line)
            r.font.name = "Consolas"
            r.font.size = Pt(9.5)
            if i < len(lines) - 1:
                r.add_break()

    def table(self, n: dict[str, Any]) -> None:
        rows = [r for part in n.get("children", []) for r in part.get("children", []) if r["type"] == "table_row"]
        if not rows:
            return
        cols = max(len(r.get("children", [])) for r in rows)
        table = self.doc.add_table(rows=len(rows), cols=cols)
        table.style = "Table Grid"
        for i, row in enumerate(rows):
            for j, cell in enumerate(row.get("children", [])):
                p = table.cell(i, j).paragraphs[0]
                self.inline(p, cell.get("children", []), bold=bool(cell["attrs"].get("header")))
        self.doc.add_paragraph()

    def directive(self, n: dict[str, Any]) -> None:
        name = n["attrs"]["name"]
        params = n["attrs"].get("params", {})
        label = "Melyik eszköz kell?" if params.get("kind") == "choose" else LABELS.get(name, name)
        if name in ("exercise", "check", "exam", "practice", "project") and params.get("id"):
            shown = self.data.get("names", {}).get(params["id"], "")
            label = f"{shown}: melyik eszköz kell?" if params.get("kind") == "choose" else shown or label
            label = label[0].upper() + label[1:]
        rung = {"try": "próba", "guided": "vezetett", "independent": "önálló", "transfer": "új helyzet"}.get(
            params.get("ladder", "")
        )
        if name == "exercise" and rung:
            label = f"{label}, {rung}"
        called = self.data.get("names", {})  # an id such as "gy-port" says nothing to a reader
        if name == "exercise" and params.get("follows") in called:
            label = f"{label}, folytatás: {called[params['follows']]}"
        if name in ("solution", "hint", "explain", "trace") and params.get("for") in called:
            label = f"{label}: {called[params['for']]}"
        if name == "prereq" and params.get("chapter"):
            label = f"{label}: {params['chapter']}"
        head = self.para()
        r = head.add_run(label)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0xB3, 0x26, 0x1E) if name == "misconception" else BLUE
        head.paragraph_format.keep_with_next = True
        outer, self.box = self.box, name
        if name == "figure":
            self.figure(params)
        if name == "code-ref":
            ref = self.data.get("code_refs", {}).get(str(n.get("line")), {})
            if ref.get("text"):
                self.code({"attrs": {"lang": "python", "params": {}}, "text": ref["text"]})
                src = self.para()
                rr = src.add_run(f"{ref.get('path')}, {ref.get('start')}–{ref.get('end')}. sor")
                rr.font.size, rr.font.color.rgb = Pt(9), GREY
        self.blocks(n.get("children", []))
        if name == "trace":  # to be filled in by hand
            self.empty_table([w.strip() for w in params.get("watch", "").split(",")])
        if name in INTERACTIVE:
            note = self.para()
            rn = note.add_run("Interaktív elem: a webes olvasóban kipróbálható.")
            rn.italic, rn.font.size, rn.font.color.rgb = True, Pt(9), GREY
        if name == "claim":
            self.claim_source(params.get("id", ""))
        self.box = outer

    def empty_table(self, names: list[str], rows: int = 6) -> None:
        t = self.doc.add_table(rows=rows + 1, cols=len(names) + 1, style="Table Grid")
        for cell, text in zip(t.rows[0].cells, ["", *names], strict=True):
            cell.paragraphs[0].add_run(text).bold = True
        for k in range(1, rows + 1):
            t.rows[k].cells[0].text = f"{k}."
        self.doc.add_paragraph()

    def figure(self, params: dict[str, str]) -> None:
        src = params.get("src", "")
        png = (self.dir / src).with_suffix(".png")
        if png.is_file():
            self.doc.add_picture(str(png), width=Cm(15))
            self.doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        alt = params.get("alt")
        if alt:
            p = self.para()
            r = p.add_run(f"Az ábra leírása: {alt}")
            r.italic, r.font.size, r.font.color.rgb = True, Pt(9), GREY

    def claim_source(self, cid: str) -> None:
        claim = self.data.get("claims", {}).get(cid) or {}
        for ev in claim.get("evidence") or []:
            if ev.get("type") == "external-doc":
                p = self.para()
                r = p.add_run(
                    f"Forrás: {ev.get('source', '')} ({ev.get('url', '')}), ellenőrizve: {ev.get('checked', '')}"
                )
                r.font.size, r.font.color.rgb = Pt(9), GREY

    def build(self) -> bytes:
        meta = self.data.get("meta", {})
        sub = self.doc.add_paragraph()
        path = self.data.get("path") or {}
        number = f"{path['number']}. fejezet" if path.get("number") else self.data.get("id", "")
        stage = (path.get("stage") or {}).get("hu")
        r = sub.add_run(", ".join(x for x in (number, stage, meta.get("title_en", "")) if x))
        r.font.color.rgb, r.font.size = GREY, Pt(10)
        self.blocks(self.data["body"].get("children", []))
        if self.data.get("glossary"):
            self.doc.add_heading("Fogalomtár", level=2)
            table = self.doc.add_table(rows=1, cols=3)
            table.style = "Table Grid"
            for j, h in enumerate(("Magyar", "Angol", "Jelentés")):
                table.cell(0, j).paragraphs[0].add_run(h).bold = True
            for term, entry in self.data["glossary"].items():
                cells = table.add_row().cells
                cells[0].paragraphs[0].add_run(str(entry.get("hu", term)))
                cells[1].paragraphs[0].add_run(str(entry.get("en", "")))
                cells[2].paragraphs[0].add_run(str(entry.get("definition", "")))
        buf = io.BytesIO()
        self.doc.save(buf)
        return buf.getvalue()


def export_chapter(data: dict[str, Any], chapter_dir: Path) -> bytes:
    """``data`` is the reader payload (``Library.chapter``)."""
    return Writer(data, chapter_dir).build()


# --- checking an exported document (used by `stacklab qa run`) ------------------------


def _texts(node: dict[str, Any]) -> list[str]:
    if node["type"] in ("text", "inline_code", "term"):
        return [node.get("text") or ""]
    if node["type"] == "code":
        return [line for line in (node.get("text") or "").split("\n") if line.strip()]
    return [t for child in node.get("children", []) for t in _texts(child)]


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def document_text(blob: bytes) -> str:
    """Paragraph and table text of a .docx, in body order, whitespace normalised."""
    doc = Document(io.BytesIO(blob))
    paragraphs = {p._p: p.text for p in doc.paragraphs}
    tables = {t._tbl: t for t in doc.tables}
    parts: list[str] = []
    for el in doc.element.body.iterchildren():
        if el in paragraphs:
            parts.append(paragraphs[el])
        elif el in tables:
            parts.extend(cell.text for row in tables[el].rows for cell in row.cells)
    return _norm("\n".join(parts))


def verify_document(data: dict[str, Any], chapter_dir: Path, blob: bytes) -> list[str]:
    """Problems with an exported chapter: text missing or out of order, figures without their image."""
    problems: list[str] = []
    text = document_text(blob)
    pos = 0
    for piece in (p for p in (_norm(t) for t in _texts(data["body"])) if p):
        found = text.find(piece, pos)
        if found < 0:
            problems.append(f"missing or out of order in the Word file: {piece[:80]!r}")
            break
        pos = found
    figures = [
        n["attrs"]["params"].get("src", "")
        for n in _walk(data["body"])
        if n.get("type") == "directive" and n.get("attrs", {}).get("name") == "figure"
    ]
    missing_png = [src for src in figures if not (chapter_dir / src).with_suffix(".png").is_file()]
    problems += [f"figure {src}: no PNG copy, so the Word file has no image" for src in missing_png]
    images = len(Document(io.BytesIO(blob)).inline_shapes)
    if images < len(figures) - len(missing_png):
        problems.append(f"{len(figures)} figure(s) but {images} image(s) in the Word file")
    return problems


def _walk(node: dict[str, Any]) -> list[dict[str, Any]]:
    return [node, *(n for child in node.get("children", []) for n in _walk(child))]
