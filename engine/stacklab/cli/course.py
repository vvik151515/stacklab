"""The course: its registry, its chapters, and everything that verifies them."""

from __future__ import annotations

import argparse
import dataclasses
import json
from collections.abc import Callable

from stacklab import FEATURE_LEVEL, registry
from stacklab.cli.common import Commands, Course
from stacklab.core import coderef, loader, parse, returning, syllabus, validate
from stacklab.qa import curriculum

# --- registry ----------------------------------------------------------------------


def registry_problems(course: Course) -> list[registry.Problem]:
    found = []
    for reg in (course.public, course.reg):  # the public course must stand on its own (ADR 0028)
        found += registry.validate(reg)
        found += [registry.Problem("error", m) for m in syllabus.validate(syllabus.load(course.content, reg), reg)]
    return list({(p.severity, p.message): p for p in found}.values())


def registry_command(args: argparse.Namespace) -> int:
    course = Course.here()
    problems = registry_problems(course)
    for p in problems:
        print(f"{p.severity}: {p.message}")
    if any(p.severity == "error" for p in problems):
        print(f"registry: INVALID ({len(problems)} problem(s))")
        return 1
    actions = {"check": registry_check, "report": registry_report, "gate": registry_gate}
    return actions[args.action](course, args)


def registry_check(course: Course, _: argparse.Namespace) -> int:
    reg, public = course.reg, course.public
    counts = f"{len(public.chapters)} chapters in {len(reg.stages)} stages, {len(reg.dimensions)} dimensions"
    if inserts := len(reg.chapters) - len(public.chapters):
        counts += f", and {inserts} private insert(s)"
    print(f"registry: OK - {counts} (feature level {FEATURE_LEVEL})")
    return 0


def registry_report(course: Course, args: argparse.Namespace) -> int:
    out = course.root / "docs" / "project" / "curriculum-status.md"
    roots = course.config.pack_roots
    text = curriculum.render(course.public, registry.compute(course.public, roots), roots)
    if args.check:
        current = out.read_text(encoding="utf-8") if out.is_file() else ""
        if current != text:
            print(f"registry: {out.relative_to(course.root)} is out of date - run `stacklab registry report`")
            return 1
        print("registry: report is up to date")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"registry: wrote {out.relative_to(course.root)}")
    return 0


def registry_gate(course: Course, args: argparse.Namespace) -> int:
    states = registry.compute(course.reg, course.config.pack_roots)
    result = registry.gate(course.reg, states, args.milestone)
    if result.ok:
        print(f"gate {result.milestone}: PASS")
        if result.open:
            print(f"  open, not blocking: {len(result.open)} (e.g. {result.open[0]})")
        return 0
    print(f"gate {result.milestone}: FAIL ({len(result.missing)} missing)")
    for m in result.missing[: args.limit]:
        print("  -", m)
    if len(result.missing) > args.limit:
        print(f"  … and {len(result.missing) - args.limit} more")
    return 1


# --- content -----------------------------------------------------------------------


def content_command(args: argparse.Namespace) -> int:
    course = Course.here()
    if args.action == "ref":
        return content_ref(course, args)
    sources = list(course.chapters().values())
    if args.chapters:
        wanted = set(args.chapters)
        unknown = wanted - {c.id for c in course.reg.chapters}
        if unknown:
            print(f"content: unknown chapter(s): {', '.join(sorted(unknown))}")
            return 2
        sources = [s for s in sources if s.chapter.id in wanted]
    if args.action == "returns":
        return content_returns(course, sources, args.at_most)
    if args.action == "ast":
        return content_ast(sources)
    return content_check(course, sources)


def content_ref(course: Course, args: argparse.Namespace) -> int:
    try:
        snip = coderef.resolve(course.root, args.path, args.symbol, args.lines)
    except coderef.CodeRefError as exc:
        print(f"content ref: {exc}")
        return 1
    print(f"path={snip.path} lines={snip.start}-{snip.end} sha256={snip.sha256}")
    return 0


def content_returns(course: Course, sources: list[loader.ChapterSource], at_most: int) -> int:
    reg = course.reg
    folders = {s.chapter.id: s.dir for s in sources if s.file.is_file() and not s.chapter.insert}
    ordered = {cid: folders[cid] for cid in reg.path if cid in folders}
    rows = returning.returns(syllabus.load(course.content, reg), ordered)
    for construct, cid, later in rows:
        if len(later) <= at_most:
            where = ", ".join(str(reg.number(x)) for x in later) or "none"
            print(f"{construct:<26} taught in {reg.number(cid):>2}  used by later tasks in: {where}")
    print(f"content returns: {len(rows)} constructs, {sum(not r[2] for r in rows)} in no later task")
    return 0


def content_ast(sources: list[loader.ChapterSource]) -> int:
    if len(sources) != 1:
        print("content ast: give exactly one chapter that has a folder")
        return 2
    parsed = parse.parse_chapter(sources[0].file.read_text(encoding="utf-8"))
    print(json.dumps(parsed.to_dict(), ensure_ascii=False, indent=2))
    return 0


def content_check(course: Course, sources: list[loader.ChapterSource]) -> int:
    from stacklab.learning import situations
    from stacklab.qa import measurable

    roots = course.config.pack_roots
    everything = validate.Context(
        repo_root=course.root,
        casebook=course.content / "packs" / "T" / "cases",
        registry=course.reg,
        repos=course.config.repos,
    )
    public = dataclasses.replace(everything, registry=course.public)
    problems = [
        validate.ContentProblem("error", folder.name, None, "chapter folder is not in the registry")
        for folder in loader.unregistered_folders(course.reg, roots)
    ]
    known = situations.find(roots).values()
    for src in sources:
        cid = src.chapter.id
        problems += validate.validate_source(src, everything if src.chapter.insert else public)
        parsed = parse.parse_chapter(src.file.read_text(encoding="utf-8"))
        unmeasured = measurable.problems(cid, parsed.meta, parsed.body.to_dict(), known)
        problems += [validate.ContentProblem("error", cid, None, message) for message in unmeasured]
    for p in problems:
        print(p)
    errors = sum(p.severity == "error" for p in problems)
    print(f"content: {len(sources)} chapter(s) checked, {errors} error(s), {len(problems) - errors} warning(s)")
    return 1 if errors else 0


# --- verification ------------------------------------------------------------------


def qa(args: argparse.Namespace) -> int:
    from stacklab.qa import runner

    course = Course.here()
    if args.chapter not in {c.id for c in course.reg.chapters}:
        print(f"qa: unknown chapter {args.chapter}")
        return 2
    src = course.chapters().get(args.chapter)
    if src is None:
        print(f"qa: chapter {args.chapter} has no folder yet")
        return 2
    reg = course.reg if src.chapter.insert else course.public
    result = runner.verify(src.chapter, src.dir, reg, course.root, args.timeout, course.config.repos)
    for line in runner.format_report(result):
        print(line)
    if not args.no_write:
        print(f"qa: wrote {runner.write(result, src.dir)}")
    return 0 if result.ok else 1


def sources_command(args: argparse.Namespace) -> int:
    from stacklab.qa import sources

    course = Course.here()
    found = course.chapters()
    missing = [c for c in args.chapters if c not in found]
    if missing:
        print(f"sources: no chapter folder for {', '.join(missing)}")
        return 2
    wanted = args.chapters or sorted(found, key=course.reg.path.index)
    quotes = {c: sources.cited(validate.load_claims(found[c].dir, lambda *a: None) or {}) for c in wanted}
    rows = sources.check([q for c in wanted for q in quotes[c]])  # together, so a shared page is read once
    bad = 0
    for cid in wanted:
        mine, rows = rows[: len(quotes[cid])], rows[len(quotes[cid]) :]
        good = sum(1 for r in mine if r["outcome"] in sources.GOOD)
        bad += len(mine) - good
        print(f"{cid}: {good} of {len(mine)} excerpt(s) confirmed on the live page")
        for r in mine:
            if r["outcome"] not in sources.GOOD:
                print(f"  {r['claim']}: {sources.MEANING[r['outcome']]} - {r['url']} {r.get('error', '')}".rstrip())
        if not args.no_write:
            sources.write(found[cid].dir, mine)
    print(f"sources: {'OK' if not bad else f'{bad} to look at'}")
    return 1 if bad else 0


def situations_command(args: argparse.Namespace) -> int:
    from stacklab.learning import challenges, situations

    course = Course.here()
    roots = course.config.pack_roots
    bad = 0
    for module in (situations, challenges):
        found = module.problems(course.reg, roots, course.content, args.seeds, only=args.only)
        for p in found:
            print(f"error: {p}")
        total = len(situations.files_of(roots, module.FOLDER, args.only))
        print(f"{module.FOLDER}: {total} checked with {args.seeds} variant(s) each, {len(found)} problem(s)")
        bad += len(found)
    return 1 if bad else 0


# --- reviews by an expert ----------------------------------------------------------


def review_command(args: argparse.Namespace) -> int:
    from stacklab.qa import review

    course = Course.here()
    found = course.chapters()
    wanted = args.chapters or sorted(found, key=course.reg.path.index)
    missing = [c for c in wanted if c not in found]
    if missing:
        print(f"review: no chapter folder for {', '.join(missing)}")
        return 2
    chosen = [found[c] for c in wanted]
    actions: dict[str, Callable[[Course, list[loader.ChapterSource], argparse.Namespace], int]] = {
        "record": review_record,
        "sheet": review_check if args.check else review_sheet,
        "status": review_status,
    }
    try:
        return actions[args.action](course, chosen, args)
    except review.ReviewError as exc:
        print(f"review: {exc}")
        return 1


def review_record(course: Course, chosen: list[loader.ChapterSource], args: argparse.Namespace) -> int:
    from stacklab.qa import review

    if len(chosen) != 1 or not (args.kind and args.by and args.verdict):
        print("review record: give one chapter and --kind, --by and --verdict")
        return 2
    src = chosen[0]
    r = review.record(src.dir, args.kind, args.by, args.verdict, args.scope or "", args.notes or "")
    print(f"review: recorded {r.kind} review of {src.chapter.id} ({r.verdict}) at {r.content_hash[:12]}")
    return review_sheet(course, chosen, args)


def review_sheet(course: Course, chosen: list[loader.ChapterSource], _: argparse.Namespace) -> int:
    from stacklab.qa import review

    for src in chosen:
        print(f"review: wrote {review.write_sheet(src.chapter, src.dir, course.reg.number(src.chapter.id))}")
    return 0


def review_check(course: Course, chosen: list[loader.ChapterSource], _: argparse.Namespace) -> int:
    from stacklab.qa import review

    stale = [
        src.chapter.id
        for src in chosen
        if not review.is_current(src.chapter, src.dir, course.reg.number(src.chapter.id))
    ]
    for cid in stale:
        print(f"review: {cid}/REVIEW.md is out of date; run: uv run stacklab review sheet {cid}")
    print(f"review: {len(chosen)} sheet(s) checked, " + ("some out of date" if stale else "all current"))
    return 1 if stale else 0


def review_status(_: Course, chosen: list[loader.ChapterSource], __: argparse.Namespace) -> int:
    from stacklab.qa import review

    for src in chosen:
        reviews, current = review.load(src.dir), registry.content_hash(src.dir)
        print(f"{src.chapter.id}: " + ", ".join(f"{k} {review.state(reviews, k, current).value}" for k in review.KINDS))
    return 0


def register(commands: Commands) -> None:
    p = commands.add_parser("registry", help="curriculum registry: check, report, gate")
    p.add_argument("action", choices=["check", "report", "gate"])
    p.add_argument("--milestone", default="v1.0")
    p.add_argument("--check", action="store_true", help="with report: fail if the generated file is out of date")
    p.add_argument("--limit", type=int, default=30)
    p.set_defaults(run=registry_command)

    p = commands.add_parser(
        "content", help="chapters: check against the content format, print the AST, hash a code-ref"
    )
    p.add_argument("action", choices=["check", "ast", "ref", "returns"])
    p.add_argument("chapters", nargs="*", help="chapter ids (check, ast)")
    p.add_argument("--path", help="ref: repository-relative file")
    p.add_argument("--symbol", help="ref: Python symbol, dotted for methods")
    p.add_argument("--lines", help="ref: line range such as 10-24")
    p.add_argument("--at-most", type=int, default=0, help="returns: list what at most this many later chapters use")
    p.set_defaults(run=content_command)

    p = commands.add_parser("qa", help="verify a chapter: run its examples, check evidence, record qa/status.json")
    actions = p.add_subparsers(dest="action", required=True)
    p = actions.add_parser("run", help="verify one chapter")
    p.add_argument("chapter")
    p.add_argument("--timeout", type=float, default=10.0, help="seconds per example")
    p.add_argument("--no-write", action="store_true", help="report only; do not write qa/status.json")
    p.set_defaults(run=qa)

    p = commands.add_parser("review", help="independent expert review: record a verdict, write REVIEW.md, show state")
    p.add_argument("action", choices=["status", "sheet", "record"])
    p.add_argument("chapters", nargs="*", help="chapter ids (default: every chapter with a folder)")
    p.add_argument("--kind", choices=["independent"], default="independent")
    p.add_argument("--by", choices=["external-expert", "peer"], help="reviewer role (never a name)")
    p.add_argument("--verdict", choices=["approved", "changes-requested"])
    p.add_argument("--scope", help="what was reviewed, e.g. sections 1-5")
    p.add_argument("--notes")
    p.add_argument("--check", action="store_true", help="with sheet: fail if a REVIEW.md is out of date")
    p.set_defaults(run=review_command)

    p = commands.add_parser("sources", help="compare the quoted excerpts with the live pages they cite (needs network)")
    p.add_argument("action", choices=["check"])
    p.add_argument("chapters", nargs="*", help="chapter ids (default: every chapter with content)")
    p.add_argument("--no-write", action="store_true", help="report only; do not write qa/sources.json")
    p.set_defaults(run=sources_command)

    p = commands.add_parser("situations", help="check the new-situation tasks: solution, known mistakes, fairness")
    p.add_argument("action", choices=["check"])
    p.add_argument("--only", default="", metavar="CHAPTER", help="only the files of this chapter, e.g. P3")
    p.add_argument("--seeds", type=int, default=4, help="variants to check of each situation (default: 4)")
    p.set_defaults(run=situations_command)
