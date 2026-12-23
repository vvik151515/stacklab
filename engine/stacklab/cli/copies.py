"""Copies of the program: the one to learn from (``stable``) and the ones to practise on (``lab``)."""

from __future__ import annotations

import argparse

from stacklab.cli.common import Commands, Course
from stacklab.storage import copies


def stable(args: argparse.Namespace) -> int:
    course = Course.here()
    try:
        if args.action == "update":
            if copies.is_running() and copies.pending_release(course.config, course.root):
                raise copies.CopyError("a tanulóalkalmazás fut; előbb zárd be az ablakát")
            r = copies.update_stable(course.config, course.root, build=not args.no_build)
            moved = f"{r['before']} -> {r['tag']}" if r["before"] and r["before"] != r["tag"] else r["tag"]
            print(f"stable: {moved}, itt: {r['path']}")
        else:
            st = copies.stable_status(course.config, course.root)
            installed, newest = st["installed"] or "nincs", st["newest"] or "nincs"
            print(f"stable: telepítve: {installed}, legújabb kiadás: {newest} ({st['path']})")
    except copies.CopyError as exc:
        print(f"stable: {exc}")
        return 1
    return 0


def lab(args: argparse.Namespace) -> int:
    if args.action != "list" and not args.name:
        print(f"lab {args.action}: add meg a gyakorlómásolat nevét (a `stacklab lab list` felsorolja őket)")
        return 2
    if args.action == "remove" and not args.yes:
        print("lab remove: ez törli a másolatot és az adatait; ha biztos vagy benne, ismételd meg a --yes kapcsolóval")
        return 2
    course = Course.here()
    cfg, root = course.config, course.root
    try:
        if args.action == "create":
            r = copies.create_lab(cfg, root, args.name, args.at)
            print(f"lab: elkészült: {r['name']}, innen: {r['at']} ({r['commit']}), itt: {r['path']}")
            print(f"     indítás:  uv run --project {r['path']} {r['command']} serve --port 8790")
        elif args.action == "list":
            labs = copies.list_labs(cfg, root)
            for one in labs:
                print(f"{one['name']:<20} {one['commit']}  {one['changed_files']} módosított fájl  {one['path']}")
            print(f"lab: {len(labs)} gyakorlómásolat")
        elif args.action == "diff":
            print(copies.diff_lab(cfg, root, args.name) or "lab: a kiindulás óta nem változott semmi")
        elif args.action == "reset":
            r = copies.reset_lab(cfg, root, args.name)
            print(f"lab: {r['name']} visszaállítva erre: {r['commit']}")
        else:
            print(f"lab: törölve: {copies.remove_lab(cfg, root, args.name)}")
    except copies.CopyError as exc:
        print(f"lab: {exc}")
        return 1
    return 0


def register(commands: Commands) -> None:
    p = commands.add_parser("stable", help="the stable learning copy, at the newest release tag")
    p.add_argument("action", choices=["status", "update"])
    p.add_argument("--no-build", action="store_true", help="update: skip the Python and web install")
    p.set_defaults(run=stable)

    p = commands.add_parser("lab", help="practice copies of this repository, outside it")
    p.add_argument("action", choices=["create", "list", "diff", "reset", "remove"])
    p.add_argument("name", nargs="?")
    p.add_argument("--at", default="HEAD", help="create: the commit, tag or branch to start from")
    p.add_argument("--yes", action="store_true", help="remove: confirm")
    p.set_defaults(run=lab)
