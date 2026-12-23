"""The page that shows how far the course is: ``docs/project/curriculum-status.md``.

It is generated from the registry and the recorded checks, so it cannot say more than was checked.
"""

from __future__ import annotations

import re
from pathlib import Path

from stacklab.registry import Chapter, ChapterStatus, Registry, State

EXAMPLE = re.compile(r"^```(?:python|terminal) id=", re.M)
TASK = re.compile(r"^:::(?:exercise|exam|project) ", re.M)


def counted(chapter_dir: Path) -> tuple[int, int]:
    """How many examples are run, and how many tasks are checked, in a chapter."""
    text = (chapter_dir / "chapter.md").read_text(encoding="utf-8")
    return len(EXAMPLE.findall(text)), len(TASK.findall(text))


def render(reg: Registry, statuses: list[ChapterStatus], pack_roots: dict[str, Path]) -> str:
    order = {cid: k for k, cid in enumerate(reg.path)}
    ready = sorted((s for s in statuses if s.located), key=lambda s: order.get(s.chapter.id, len(order)))
    lines = [
        "# A tananyag állapota",
        "",
        "> A `stacklab registry report` készíti; kézzel nem kell módosítani.",
        "",
        "A tananyag minden fejezete, a tanulás sorrendjében. A magyar címek mellett ott az angol is.",
        "",
        *_finished(reg, ready, pack_roots),
        *_checks(reg, ready),
        *_path(reg, {s.chapter.id for s in ready}),
        *_route(reg),
        *_threads(reg),
        *_cases(statuses),
    ]
    return "\n".join(lines).rstrip() + "\n"


def _title(c: Chapter) -> str:
    return f"{c.hu} / {c.en}"


def _finished(reg: Registry, ready: list[ChapterStatus], pack_roots: dict[str, Path]) -> list[str]:
    rows, examples, tasks = [], 0, 0
    for s in ready:
        e, t = counted(pack_roots[s.chapter.pack] / s.chapter.id)
        examples, tasks = examples + e, tasks + t
        rows.append(f"| {reg.number(s.chapter.id) or '–'} | {_title(s.chapter)} | {e} | {t} |")
    return [
        "## Kész fejezetek",
        "",
        f"{len(reg.path)} fejezetből {len(ready)}, bennük {examples} lefuttatott példa és {tasks} ellenőrzött feladat.",
        "A feladatok között vannak a rövid próbák, a vizsgafeladatok és a fejezetzáró programok is.",
        "",
        "| # | Fejezet | Példa | Feladat |",
        "|---|---|---|---|",
        *rows,
        "",
    ]


def _checks(reg: Registry, ready: list[ChapterStatus]) -> list[str]:
    """Which points of the chapter standard are met, by all of the finished chapters or by some."""
    met, partly, later = [], [], []
    for d in reg.dimensions:
        states = [s.states[d.id] for s in ready]
        if all(x is State.NOT_AVAILABLE for x in states):
            later.append(f"{d.hu} ({d.required_from})")
        elif all(x is State.DONE for x in states):
            met.append(d.hu)
        else:
            open_in = [s.chapter.id for s in ready if s.states[d.id] is not State.DONE]
            where = "minden fejezetben" if len(open_in) == len(ready) else "itt: " + ", ".join(open_in)
            partly.append(f"{d.hu}, {where}" + ("" if d.blocking else ". Kiadást nem akadályoz"))
    return [
        "### Mi van bennük ellenőrizve",
        "",
        "Egy szempont csak a fejezet jelenlegi szövegére számít teljesítettnek: ha a szöveg változik, újra kell",
        "ellenőrizni.",
        "",
        f"- **Minden kész fejezetben megvan:** {', '.join(met) or 'egyik sem'}.",
        *[f"- **Még hiányzik:** {x}." for x in partly],
        f"- **Későbbi változatban érkezik:** {', '.join(later) or 'nincs ilyen'}.",
        "",
        "Amit a tanuló jelez egy fejezetről (érthetőség, használhatóság, nehézség), az alkalmazásban marad, és soha",
        "nem számít jóváhagyásnak ([ADR 0014](../adr/0014-four-kinds-of-verification.md)).",
        "",
    ]


def _path(reg: Registry, ready: set[str]) -> list[str]:
    lines = ["## A tanulási út", ""] if reg.stages else []
    for i, stage in enumerate(reg.stages, 1):
        done = sum(c in ready for c in stage.chapters)
        lines += [f"### {i}. {stage.hu} / {stage.en}", "", f"{len(stage.chapters)} fejezetből {done} kész.", ""]
        lines += ["| # | Azonosító | Fejezet | Állapot |", "|---|---|---|---|"]
        for cid in stage.chapters:
            c = reg.chapter(cid)
            state = "kész" if cid in ready else f"tervezett: {c.target}"
            lines.append(f"| {reg.number(cid)} | {cid} | {_title(c)} | {state} |")
        lines.append("")
    return lines


def _route(reg: Registry) -> list[str]:
    if not reg.route:
        return []
    station, together = reg.stations(), 0
    lines = ["## A rövidebb útvonal", "", "| Állomás | Új fejezetek | Összesen |", "|---|---|---|"]
    for r in reg.route:
        new = [c for c in reg.path if station.get(c) == r.id]
        together += len(new)
        lines.append(f"| {r.hu} / {r.en} | {', '.join(new)} | {together} |")
    return [*lines, ""]


def _threads(reg: Registry) -> list[str]:
    if not reg.threads:
        return []
    lines = ["## Fejezetről fejezetre növekvő programok", "", "| Program | Fejezetek |", "|---|---|"]
    return [*lines, *(f"| {t.hu} / {t.en} | {' → '.join(t.chapters)} |" for t in reg.threads), ""]


def _cases(statuses: list[ChapterStatus]) -> list[str]:
    with_cases = [s.chapter for s in statuses if s.chapter.cases]
    if not with_cases:
        return []
    title = "## Fejezetek, amelyek a StackLabot is esettanulmányként használják"
    lines = [title, "", "| Fejezet | Esettanulmány |", "|---|---|"]
    return [*lines, *(f"| {c.id} {_title(c)} | {', '.join(c.cases)} |" for c in with_cases), ""]
