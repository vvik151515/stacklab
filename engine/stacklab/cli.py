"""Command-line entry point: ``stacklab <command>``."""

from __future__ import annotations

import argparse
import dataclasses
import json
import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING

from stacklab import FEATURE_LEVEL, __version__, registry
from stacklab.config import load_config

if TYPE_CHECKING:
    from stacklab.storage.profiles import Profiles


def _is_stacklab_repo(path: Path) -> bool:
    return (path / "content" / "registry.yaml").is_file() and (path / "engine" / "stacklab").is_dir()


def _repo_root() -> Path:
    """The StackLab repository to work on.

    The git work tree of the current folder wins when it is a StackLab repository
    (a lab copy, for example); otherwise the repository this package was
    installed from, so the command also works from any other folder.
    """
    proc = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False)
    if proc.returncode == 0 and _is_stacklab_repo(Path(proc.stdout.strip())):
        return Path(proc.stdout.strip())
    installed = Path(__file__).resolve().parents[2]
    return installed if _is_stacklab_repo(installed) else Path.cwd()


def _sources(args: argparse.Namespace) -> int:
    from stacklab.core import loader
    from stacklab.core.validate import load_claims
    from stacklab.qa import sources

    root = _repo_root()
    reg = registry.load(root / "content", load_config(root).pack_roots)
    found = {s.chapter.id: s for s in loader.find_chapters(reg, load_config(root).pack_roots)}
    missing = [c for c in args.chapters if c not in found]
    if missing:
        print(f"sources: no chapter folder for {', '.join(missing)}")
        return 2
    wanted = args.chapters or sorted(found, key=reg.path.index)
    quotes = {c: sources.cited(load_claims(found[c].dir, lambda *a: None) or {}) for c in wanted}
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


def _situations(args: argparse.Namespace) -> int:
    from stacklab.learning import challenges, situations

    root = _repo_root()
    roots = load_config(root).pack_roots
    reg = registry.load(root / "content", roots)
    bad = 0
    for module in (situations, challenges):
        found = module.problems(reg, roots, root / "content", args.seeds, only=args.only)
        for p in found:
            print(f"error: {p}")
        total = len(situations.files_of(roots, module.FOLDER, args.only))
        print(f"{module.FOLDER}: {total} checked with {args.seeds} variant(s) each, {len(found)} problem(s)")
        bad += len(found)
    return 1 if bad else 0


def cmd_registry(args: argparse.Namespace) -> int:
    from stacklab.core import syllabus

    root = _repo_root()
    cfg = load_config(root)
    public = registry.load(root / "content")
    reg = registry.load(root / "content", cfg.pack_roots)
    problems = []
    for r in (public, reg):  # the public course must stand on its own (ADR 0028)
        problems += registry.validate(r)
        problems += [registry.Problem("error", m) for m in syllabus.validate(syllabus.load(root / "content", r), r)]
    problems = list({(p.severity, p.message): p for p in problems}.values())
    for p in problems:
        print(f"{p.severity}: {p.message}")
    if any(p.severity == "error" for p in problems):
        print(f"registry: INVALID ({len(problems)} problem(s))")
        return 1

    statuses = registry.compute(reg, cfg.pack_roots)

    if args.action == "check":
        counts = f"{len(public.chapters)} chapters in {len(reg.stages)} stages, {len(reg.dimensions)} dimensions"
        if inserts := len(reg.chapters) - len(public.chapters):
            counts += f", and {inserts} private insert(s)"
        print(f"registry: OK - {counts} (feature level {FEATURE_LEVEL})")
        return 0
    if args.action == "report":
        out = root / "docs" / "curriculum" / "STATUS.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        text = registry.render_markdown(public, registry.compute(public, cfg.pack_roots))
        if args.check:
            current = out.read_text(encoding="utf-8") if out.is_file() else ""
            if current != text:
                print(f"registry: {out.relative_to(root)} is out of date - run `stacklab registry report`")
                return 1
            print("registry: report is up to date")
            return 0
        out.write_text(text, encoding="utf-8", newline="\n")
        print(f"registry: wrote {out.relative_to(root)}")
        return 0
    if args.action == "gate":
        result = registry.gate(reg, statuses, args.milestone)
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
    return 2


def cmd_qa(args: argparse.Namespace) -> int:
    from stacklab.core import loader
    from stacklab.qa import runner

    root = _repo_root()
    reg = registry.load(root / "content", load_config(root).pack_roots)
    if args.chapter not in {c.id for c in reg.chapters}:
        print(f"qa: unknown chapter {args.chapter}")
        return 2
    found = [s for s in loader.find_chapters(reg, load_config(root).pack_roots) if s.chapter.id == args.chapter]
    if not found:
        print(f"qa: chapter {args.chapter} has no folder yet")
        return 2
    src = found[0]
    if not src.chapter.insert:
        reg = registry.load(root / "content")  # a public chapter is verified without the private packs
    result = runner.verify(src.chapter, src.dir, reg, root, args.timeout, load_config(root).repos)
    for line in runner.format_report(result):
        print(line)
    if not args.no_write:
        print(f"qa: wrote {runner.write(result, src.dir)}")
    return 0 if result.ok else 1


def cmd_review(args: argparse.Namespace) -> int:
    from stacklab.core import loader
    from stacklab.qa import review

    root = _repo_root()
    reg = registry.load(root / "content", load_config(root).pack_roots)
    sources = {s.chapter.id: s for s in loader.find_chapters(reg, load_config(root).pack_roots)}
    wanted = args.chapters or sorted(sources, key=reg.path.index)
    missing = [c for c in wanted if c not in sources]
    stale = False
    if missing:
        print(f"review: no chapter folder for {', '.join(missing)}")
        return 2
    try:
        if args.action == "record":
            if len(wanted) != 1 or not (args.kind and args.by and args.verdict):
                print("review record: give one chapter and --kind, --by and --verdict")
                return 2
            src = sources[wanted[0]]
            r = review.record(src.dir, args.kind, args.by, args.verdict, args.scope or "", args.notes or "")
            print(f"review: recorded {r.kind} review of {src.chapter.id} ({r.verdict}) at {r.content_hash[:12]}")
            wanted = [src.chapter.id]
        for cid in wanted:
            src = sources[cid]
            num = reg.number(cid)
            if args.action == "sheet" and args.check:
                if not review.is_current(src.chapter, src.dir, num):
                    print(f"review: {cid}/REVIEW.md is out of date; run: uv run stacklab review sheet {cid}")
                    stale = True
            elif args.action in ("sheet", "record"):
                print(f"review: wrote {review.write_sheet(src.chapter, src.dir, num)}")
            else:
                revs = review.load(src.dir)
                h = registry.content_hash(src.dir)
                parts = [f"{k} {review.state(revs, k, h).value}" for k in review.KINDS]
                print(f"{cid}: " + ", ".join(parts))
    except review.ReviewError as exc:
        print(f"review: {exc}")
        return 1
    if args.action == "sheet" and args.check:
        print(f"review: {len(wanted)} sheet(s) checked, " + ("some out of date" if stale else "all current"))
    return 1 if stale else 0


def cmd_stable(args: argparse.Namespace) -> int:
    from stacklab.storage import copies

    root = _repo_root()
    cfg = load_config(root)
    try:
        if args.action == "update":
            if copies.is_running() and copies.pending_release(cfg, root):
                raise copies.CopyError("the learning app is running; close its window first")
            r = copies.update_stable(cfg, root, build=not args.no_build)
            moved = f"{r['before']} -> {r['tag']}" if r["before"] and r["before"] != r["tag"] else r["tag"]
            print(f"stable: {moved} in {r['path']}")
        else:
            st = copies.stable_status(cfg, root)
            print(
                f"stable: installed {st['installed'] or 'none'}, newest release {st['newest'] or 'none'} ({st['path']})"
            )
    except copies.CopyError as exc:
        print(f"stable: {exc}")
        return 1
    return 0


def cmd_learn(args: argparse.Namespace) -> int:
    import subprocess

    from stacklab.storage import copies

    root = _repo_root()
    cfg = load_config(root)
    newer = copies.pending_release(cfg, root)
    if copies.is_running():
        import webbrowser

        print("StackLab: már fut egy másik ablakban, megnyitom a böngészőben.")
        if newer:
            print(f"StackLab: új kiadás is van ({newer}). Zárd be azt az ablakot, és indítsd újra a programot.")
        webbrowser.open(f"http://127.0.0.1:{copies.PORT}/")
        return 0
    if newer:
        print(f"StackLab: új kiadás érkezett ({newer}). Frissítek, ez egy-két percig tarthat.")
        try:
            copies.update_stable(cfg, root)
        except copies.CopyError as exc:
            print(f"StackLab: a frissítés most nem sikerült, a korábbi változat indul.\n{exc}")
    cmd, cwd, what = copies.learn_command(cfg, root)
    print(f"StackLab: starting from the {what}")
    return subprocess.run(cmd, cwd=cwd, check=False).returncode


def cmd_lab(args: argparse.Namespace) -> int:
    from stacklab.storage import copies

    root = _repo_root()
    cfg = load_config(root)
    if args.action != "list" and not args.name:
        print(f"lab {args.action}: give the lab's name (see `stacklab lab list`)")
        return 2
    try:
        if args.action == "create":
            r = copies.create_lab(cfg, root, args.name, args.at)
            print(f"lab: created {r['name']} at {r['at']} ({r['commit']}) in {r['path']}")
            print(f"     run it:  uv run --project {r['path']} {r['command']} serve --port 8790")
        elif args.action == "list":
            labs = copies.list_labs(cfg, root)
            for lab in labs:
                print(f"{lab['name']:<20} {lab['commit']}  {lab['changed_files']} changed file(s)  {lab['path']}")
            print(f"lab: {len(labs)} practice cop{'y' if len(labs) == 1 else 'ies'}")
        elif args.action == "diff":
            print(copies.diff_lab(cfg, root, args.name) or "lab: no changes since the start")
        elif args.action == "reset":
            r = copies.reset_lab(cfg, root, args.name)
            print(f"lab: {r['name']} is back at {r['commit']}")
        elif args.action == "remove":
            if not args.yes:
                print("lab remove: this deletes the copy and its data; repeat with --yes to confirm")
                return 2
            print(f"lab: removed {copies.remove_lab(cfg, root, args.name)}")
    except copies.CopyError as exc:
        print(f"lab: {exc}")
        return 1
    return 0


def _profiles(root: Path) -> Profiles:
    from stacklab.storage.profiles import Profiles

    cfg = load_config(root)
    return Profiles(cfg.userdata or (root.parent / "userdata"))


def _pick_profile(profiles: Profiles, wanted: str | None) -> str:
    """The profile meant by a name or id; without one, the only profile there is."""
    from stacklab.storage.profiles import ProfileError

    found = [p for p in profiles.all() if wanted is None or wanted in (p["id"], p["name"])]
    if len(found) == 1:
        return str(found[0]["id"])
    if wanted is None and found:
        raise ProfileError("there are several profiles; name one with --profile (see `stacklab profile list`)")
    raise ProfileError(f"no profile called {wanted}" if wanted else "no profile yet; start the app and make one")


def cmd_profile(args: argparse.Namespace) -> int:
    from stacklab.storage.profiles import SUFFIX, ProfileError

    profiles = _profiles(_repo_root())
    try:
        if args.action == "list":
            rows = profiles.all()
            for p in rows:
                print(
                    f"{p['id']}  {p['name']:<24} {len(p['chapters'])} chapter(s), last used {p['last_used'] or 'never'}"
                )
            print(f"profile: {len(rows)} profile(s) in {profiles.root}")
        elif args.action == "export":
            pid = _pick_profile(profiles, args.profile)
            out = Path(args.file or f"{pid}{SUFFIX}")
            if out.exists():
                raise ProfileError(f"{out} already exists")
            out.write_bytes(profiles.export(pid))
            print(f"profile: wrote {out} ({out.stat().st_size} B)")
        else:
            if not args.file:
                print("profile import: give the exported file")
                return 2
            info = profiles.import_file(Path(args.file).read_bytes(), args.profile)
            print(f"profile: imported as {info['name']} ({info['id']}) {info['counts']}")
    except (ProfileError, OSError) as exc:
        print(f"profile: {exc}")
        return 1
    return 0


def cmd_docs(args: argparse.Namespace) -> int:
    from stacklab.storage.shelf import ARCHIVE, Shelf, ShelfError

    root = _repo_root()
    shelf = Shelf(load_config(root).userdata or (root.parent / "userdata"))
    try:
        if args.action == "download":
            print(f"docs: downloading {ARCHIVE}")
            shelf.download()
        elif args.action == "remove":
            shelf.remove()
    except ShelfError as exc:
        print(f"docs: {exc}")
        return 1
    s = shelf.status()
    print(
        f"docs: Python {s['version']}, {s['size'] / 1e6:.0f} MB, {shelf.file}"
        if s["installed"]
        else "docs: not installed"
    )
    return 0


def cmd_backup(args: argparse.Namespace) -> int:
    from stacklab.storage import backup
    from stacklab.storage.profiles import ProfileError

    profiles = _profiles(_repo_root())
    try:
        db = profiles.db(_pick_profile(profiles, args.profile))
        if args.action == "create":
            b = backup.create(db, "manual")
            print(f"backup: wrote {backup.folder(db) / b['name']} ({b['counts']})")
        elif args.action == "list":
            items = backup.list_backups(db)
            for b in items:
                print(f"{b['name']}  {b['size']:>9} B  {b['counts']}")
            print(f"backup: {len(items)} backup(s) in {backup.folder(db)}")
        else:
            if not args.name:
                print("backup restore: give the backup name (see `stacklab backup list`)")
                return 2
            r = backup.restore(db, args.name)
            print(f"backup: restored {r['restored']} {r['counts']}; the previous state is in {r['before']}")
    except (backup.BackupError, ProfileError) as exc:
        print(f"backup: {exc}")
        return 1
    return 0


def cmd_serve(args: argparse.Namespace) -> int:
    import uvicorn

    from stacklab.server.app import create_app

    root = _repo_root()
    dist = root / "web" / "dist"
    if not (dist / "index.html").is_file():
        print("serve: the web reader is not built yet; run: npm --prefix web ci; npm --prefix web run build")
        return 2
    app = create_app(root, load_config(root), dist, args.port)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"StackLab: {url}  (stop with Ctrl+C)")
    if args.open:
        import webbrowser

        webbrowser.open(url)
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")
    return 0


def cmd_content(args: argparse.Namespace) -> int:
    from stacklab.core import coderef, loader, parse, returning, syllabus, validate
    from stacklab.learning import situations
    from stacklab.qa import measurable

    root = _repo_root()
    if args.action == "ref":
        try:
            snip = coderef.resolve(root, args.path, args.symbol, args.lines)
        except coderef.CodeRefError as exc:
            print(f"content ref: {exc}")
            return 1
        print(f"path={snip.path} lines={snip.start}-{snip.end} sha256={snip.sha256}")
        return 0

    reg = registry.load(root / "content", load_config(root).pack_roots)
    sources = loader.find_chapters(reg, load_config(root).pack_roots)
    if args.chapters:
        wanted = set(args.chapters)
        unknown = wanted - {c.id for c in reg.chapters}
        if unknown:
            print(f"content: unknown chapter(s): {', '.join(sorted(unknown))}")
            return 2
        sources = [s for s in sources if s.chapter.id in wanted]
    if args.action == "returns":
        folders = {s.chapter.id: s.dir for s in sources if s.file.is_file() and not s.chapter.insert}
        ordered = {cid: folders[cid] for cid in reg.path if cid in folders}
        rows = returning.returns(syllabus.load(root / "content", reg), ordered)
        for construct, cid, later in rows:
            if len(later) <= args.at_most:
                where = ", ".join(str(reg.number(x)) for x in later) or "none"
                print(f"{construct:<26} taught in {reg.number(cid):>2}  used by later tasks in: {where}")
        print(f"content returns: {len(rows)} constructs, {sum(not r[2] for r in rows)} in no later task")
        return 0
    if args.action == "ast":
        if len(sources) != 1:
            print("content ast: give exactly one chapter that has a folder")
            return 2
        parsed = parse.parse_chapter(sources[0].file.read_text(encoding="utf-8"))
        print(json.dumps(parsed.to_dict(), ensure_ascii=False, indent=2))
        return 0

    ctx = validate.Context(
        repo_root=root,
        casebook=root / "content" / "packs" / "T" / "cases",
        registry=reg,
        repos=load_config(root).repos,
    )
    # a public chapter is checked without the private packs, so it cannot rely on one (ADR 0028)
    public = dataclasses.replace(ctx, registry=registry.load(root / "content"))
    problems: list[validate.ContentProblem] = []
    for d in loader.unregistered_folders(reg, load_config(root).pack_roots):
        problems.append(validate.ContentProblem("error", d.name, None, "chapter folder is not in the registry"))
    known = situations.find(load_config(root).pack_roots).values()
    for src in sources:
        problems.extend(validate.validate_source(src, ctx if src.chapter.insert else public))
        parsed = parse.parse_chapter(src.file.read_text(encoding="utf-8"))
        problems.extend(
            validate.ContentProblem("error", src.chapter.id, None, message)
            for message in measurable.problems(src.chapter.id, parsed.meta, parsed.body.to_dict(), known)
        )
    for p in problems:
        print(p)
    errors = sum(p.severity == "error" for p in problems)
    print(f"content: {len(sources)} chapter(s) checked, {errors} error(s), {len(problems) - errors} warning(s)")
    return 1 if errors else 0


NEXT_STEP_MARKER = "## Következő lépés"


def next_step(devnotes: Path | None) -> str:
    """The next step from the private handover notes, if configured."""
    handover = devnotes / "HANDOVER.md" if devnotes else None
    if handover is None or not handover.is_file():
        return "next step: see docs/roadmap.md (no local handover notes configured)"
    text = handover.read_text(encoding="utf-8")
    if NEXT_STEP_MARKER not in text:
        return f"next step: {handover.name} has no '{NEXT_STEP_MARKER}' section"
    section = text.split(NEXT_STEP_MARKER, 1)[1].split("\n## ", 1)[0].strip()
    return f"Következő lépés ({handover.name}):\n{section}"


def cmd_status(_: argparse.Namespace) -> int:
    root = _repo_root()

    def git(*a: str) -> str:
        p = subprocess.run(["git", *a], cwd=root, capture_output=True, text=True, check=False)
        return p.stdout.strip() if p.returncode == 0 else "(unavailable)"

    print(f"stacklab {__version__} · feature level {FEATURE_LEVEL}")
    print(f"branch: {git('rev-parse', '--abbrev-ref', 'HEAD')}")
    print(f"last commit: {git('log', '-1', '--format=%h %s')}")
    dirty = git("status", "--porcelain")
    print(f"working tree: {'clean' if not dirty else str(len(dirty.splitlines())) + ' change(s)'}")

    cfg = load_config(root)
    print()
    print(next_step(cfg.devnotes))

    reg = registry.load(root / "content", cfg.pack_roots)
    statuses = registry.compute(reg, cfg.pack_roots)
    done = sum(1 for s in statuses for v in s.states.values() if v is registry.State.DONE)
    avail = sum(1 for s in statuses for v in s.states.values() if v is not registry.State.NOT_AVAILABLE)
    print(f"\ncurriculum: {len(statuses)} chapters; {done}/{avail} available chapter-dimensions done")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="stacklab")
    parser.add_argument("--version", action="version", version=f"stacklab {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_reg = sub.add_parser("registry", help="curriculum registry: check, report, gate")
    p_reg.add_argument("action", choices=["check", "report", "gate"])
    p_reg.add_argument("--milestone", default="v1.0")
    p_reg.add_argument("--check", action="store_true", help="with report: fail if the generated file is out of date")
    p_reg.add_argument("--limit", type=int, default=30)
    p_reg.set_defaults(func=cmd_registry)

    p_status = sub.add_parser("status", help="show git state, the next step and a curriculum summary")
    p_status.set_defaults(func=cmd_status)

    p_ct = sub.add_parser("content", help="chapters: check against the content format, print the AST, hash a code-ref")
    p_ct.add_argument("action", choices=["check", "ast", "ref", "returns"])
    p_ct.add_argument("chapters", nargs="*", help="chapter ids (check, ast)")
    p_ct.add_argument("--path", help="ref: repository-relative file")
    p_ct.add_argument("--symbol", help="ref: Python symbol, dotted for methods")
    p_ct.add_argument("--lines", help="ref: line range such as 10-24")
    p_ct.add_argument("--at-most", type=int, default=0, help="returns: list what at most this many later chapters use")
    p_ct.set_defaults(func=cmd_content)

    p_qa = sub.add_parser("qa", help="verify a chapter: run its examples, check evidence, record qa/status.json")
    qa_sub = p_qa.add_subparsers(dest="action", required=True)
    p_qa_run = qa_sub.add_parser("run", help="verify one chapter")
    p_qa_run.add_argument("chapter")
    p_qa_run.add_argument("--timeout", type=float, default=10.0, help="seconds per example")
    p_qa_run.add_argument("--no-write", action="store_true", help="report only; do not write qa/status.json")
    p_qa.set_defaults(func=cmd_qa)

    p_rv = sub.add_parser("review", help="independent expert review: record a verdict, write REVIEW.md, show state")
    p_rv.add_argument("action", choices=["status", "sheet", "record"])
    p_rv.add_argument("chapters", nargs="*", help="chapter ids (default: every chapter with a folder)")
    p_rv.add_argument("--kind", choices=["independent"], default="independent")
    p_rv.add_argument("--by", choices=["external-expert", "peer"], help="reviewer role (never a name)")
    p_rv.add_argument("--verdict", choices=["approved", "changes-requested"])
    p_rv.add_argument("--scope", help="what was reviewed, e.g. sections 1-5")
    p_rv.add_argument("--notes")
    p_rv.add_argument("--check", action="store_true", help="with sheet: fail if a REVIEW.md is out of date")
    p_rv.set_defaults(func=cmd_review)

    p_learn = sub.add_parser("learn", help="start the learning app: the stable copy if installed, else this checkout")
    p_learn.set_defaults(func=cmd_learn)

    p_st = sub.add_parser("stable", help="the stable learning copy, at the newest release tag")
    p_st.add_argument("action", choices=["status", "update"])
    p_st.add_argument("--no-build", action="store_true", help="update: skip the Python and web install")
    p_st.set_defaults(func=cmd_stable)

    p_lab = sub.add_parser("lab", help="practice copies of this repository, outside it")
    p_lab.add_argument("action", choices=["create", "list", "diff", "reset", "remove"])
    p_lab.add_argument("name", nargs="?")
    p_lab.add_argument("--at", default="HEAD", help="create: the commit, tag or branch to start from")
    p_lab.add_argument("--yes", action="store_true", help="remove: confirm")
    p_lab.set_defaults(func=cmd_lab)

    p_bk = sub.add_parser("backup", help="learner data: back up, list, restore (outside the repository)")
    p_bk.add_argument("action", choices=["create", "list", "restore"])
    p_bk.add_argument("name", nargs="?", help="with restore: the backup's file name")
    p_bk.add_argument("--profile", help="the learner's name or id; not needed when there is only one")
    p_bk.set_defaults(func=cmd_backup)

    p_docs = sub.add_parser("docs", help="offline copy of the Python documentation (download needs network)")
    p_docs.add_argument("action", choices=["status", "download", "remove"])
    p_docs.set_defaults(func=cmd_docs)

    p_pf = sub.add_parser("profile", help="learner profiles: list, export to a file, import on another computer")
    p_pf.add_argument("action", choices=["list", "export", "import"])
    p_pf.add_argument("file", nargs="?", help="export: where to write; import: the exported file")
    p_pf.add_argument("--profile", help="export: which learner; import: the name to give")
    p_pf.set_defaults(func=cmd_profile)

    p_srv = sub.add_parser("serve", help="start the local web reader on 127.0.0.1")
    p_srv.add_argument("--port", type=int, default=8765)
    p_srv.add_argument("--open", action="store_true", help="open the browser")
    p_srv.set_defaults(func=cmd_serve)

    sources = sub.add_parser(
        "sources", help="compare the quoted excerpts with the live pages they cite (needs network)"
    )
    sources.add_argument("action", choices=["check"])
    sources.add_argument("chapters", nargs="*", help="chapter ids (default: every chapter with content)")
    sources.add_argument("--no-write", action="store_true", help="report only; do not write qa/sources.json")

    situations = sub.add_parser("situations", help="check the new-situation tasks: solution, known mistakes, fairness")
    situations.add_argument("action", choices=["check"])
    situations.add_argument("--only", default="", metavar="CHAPTER", help="only the files of this chapter, e.g. P3")
    situations.add_argument("--seeds", type=int, default=4, help="variants to check of each situation (default: 4)")

    sub.add_parser("no-stub", help="fail if engine code contains placeholders")

    p_rc = sub.add_parser("repo-check", help="verify the GitHub repository is private (authenticated)")
    p_rc.add_argument("--record-id", action="store_true")

    p_ps = sub.add_parser("privacy-scan", help="scan for private material")
    p_ps.add_argument("rest", nargs=argparse.REMAINDER)

    args = parser.parse_args(argv)
    if args.command == "repo-check":
        from stacklab.gh import repo_check

        return repo_check.main(["--repo-root", str(_repo_root())] + (["--record-id"] if args.record_id else []))
    if args.command == "sources":
        return _sources(args)
    if args.command == "situations":
        return _situations(args)
    if args.command == "no-stub":
        from stacklab.qa import no_stub

        return no_stub.main([str(_repo_root() / "engine" / "stacklab")])
    if args.command == "privacy-scan":
        from stacklab.privacy import scan

        return scan.main(["--repo-root", str(_repo_root()), *args.rest])
    result: int = args.func(args)
    return result


if __name__ == "__main__":
    sys.exit(main())
