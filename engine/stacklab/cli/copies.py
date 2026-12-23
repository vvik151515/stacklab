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
                raise copies.CopyError("the learning app is running; close its window first")
            r = copies.update_stable(course.config, course.root, build=not args.no_build)
            moved = f"{r['before']} -> {r['tag']}" if r["before"] and r["before"] != r["tag"] else r["tag"]
            print(f"stable: {moved} in {r['path']}")
        else:
            st = copies.stable_status(course.config, course.root)
            installed, newest = st["installed"] or "none", st["newest"] or "none"
            print(f"stable: installed {installed}, newest release {newest} ({st['path']})")
    except copies.CopyError as exc:
        print(f"stable: {exc}")
        return 1
    return 0


def lab(args: argparse.Namespace) -> int:
    if args.action != "list" and not args.name:
        print(f"lab {args.action}: give the lab's name (see `stacklab lab list`)")
        return 2
    if args.action == "remove" and not args.yes:
        print("lab remove: this deletes the copy and its data; repeat with --yes to confirm")
        return 2
    course = Course.here()
    cfg, root = course.config, course.root
    try:
        if args.action == "create":
            r = copies.create_lab(cfg, root, args.name, args.at)
            print(f"lab: created {r['name']} at {r['at']} ({r['commit']}) in {r['path']}")
            print(f"     run it:  uv run --project {r['path']} {r['command']} serve --port 8790")
        elif args.action == "list":
            labs = copies.list_labs(cfg, root)
            for one in labs:
                print(f"{one['name']:<20} {one['commit']}  {one['changed_files']} changed file(s)  {one['path']}")
            print(f"lab: {len(labs)} practice cop{'y' if len(labs) == 1 else 'ies'}")
        elif args.action == "diff":
            print(copies.diff_lab(cfg, root, args.name) or "lab: no changes since the start")
        elif args.action == "reset":
            r = copies.reset_lab(cfg, root, args.name)
            print(f"lab: {r['name']} is back at {r['commit']}")
        else:
            print(f"lab: removed {copies.remove_lab(cfg, root, args.name)}")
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
