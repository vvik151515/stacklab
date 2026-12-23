"""The learner's data: ``profile``, ``backup``, and the offline documentation (``docs``)."""

from __future__ import annotations

import argparse
from pathlib import Path

from stacklab.cli.common import Commands, Course
from stacklab.storage import backup as backups
from stacklab.storage.profiles import SUFFIX, ProfileError, Profiles
from stacklab.storage.shelf import ARCHIVE, Shelf, ShelfError

TABLES = {"events": "esemény", "code": "mentett kód", "notes": "jegyzet", "feedback": "visszajelzés"}


def contents(counts: dict[str, int]) -> str:
    """What a profile or a backup holds, in words; a saved position is not worth a mention."""
    return ", ".join(f"{counts[k]} {word}" for k, word in TABLES.items() if k in counts)


def pick_profile(profiles: Profiles, wanted: str | None) -> str:
    """The profile meant by a name or id; without one, the only profile there is."""
    found = [p for p in profiles.all() if wanted is None or wanted in (p["id"], p["name"])]
    if len(found) == 1:
        return str(found[0]["id"])
    if wanted is None and found:
        raise ProfileError(
            "több profil is van; nevezd meg az egyiket a --profile kapcsolóval (lista: `stacklab profile list`)"
        )
    raise ProfileError(
        f"nincs {wanted} nevű profil" if wanted else "még nincs profil; indítsd el az alkalmazást, és hozz létre egyet"
    )


def profile(args: argparse.Namespace) -> int:
    profiles = Profiles(Course.here().userdata)
    try:
        if args.action == "list":
            rows = profiles.all()
            for p in rows:
                used = p["last_used"] or "még soha"
                print(f"{p['id']}  {p['name']:<24} {len(p['chapters'])} fejezet, utoljára használva: {used}")
            print(f"profile: {len(rows)} profil, itt: {profiles.root}")
        elif args.action == "export":
            pid = pick_profile(profiles, args.profile)
            out = Path(args.file or f"{pid}{SUFFIX}")
            if out.exists():
                raise ProfileError(f"már létezik: {out}")
            out.write_bytes(profiles.export(pid))
            print(f"profile: elkészült: {out} ({out.stat().st_size} B)")
        else:
            if not args.file:
                print("profile import: add meg a kiexportált fájlt")
                return 2
            info = profiles.import_file(Path(args.file).read_bytes(), args.profile)
            print(f"profile: beolvasva, a neve {info['name']} ({info['id']}): {contents(info['counts'])}")
    except (ProfileError, OSError) as exc:
        print(f"profile: {exc}")
        return 1
    return 0


def backup(args: argparse.Namespace) -> int:
    profiles = Profiles(Course.here().userdata)
    try:
        db = profiles.db(pick_profile(profiles, args.profile))
        if args.action == "create":
            made = backups.create(db, "manual")
            print(f"backup: elkészült: {backups.folder(db) / made['name']} ({contents(made['counts'])})")
        elif args.action == "list":
            items = backups.list_backups(db)
            for b in items:
                print(f"{b['name']}  {b['size']:>9} B  {contents(b['counts'])}")
            print(f"backup: {len(items)} mentés, itt: {backups.folder(db)}")
        else:
            if not args.name:
                print("backup restore: add meg a mentés nevét (a `stacklab backup list` felsorolja őket)")
                return 2
            r = backups.restore(db, args.name)
            print(f"backup: visszaállítva: {r['restored']} ({contents(r['counts'])})")
            print(f"        az előző állapot mentése: {r['before']}")
    except (backups.BackupError, ProfileError) as exc:
        print(f"backup: {exc}")
        return 1
    return 0


def docs(args: argparse.Namespace) -> int:
    shelf = Shelf(Course.here().userdata)
    try:
        if args.action == "download":
            print(f"docs: letöltés: {ARCHIVE}")
            shelf.download()
        elif args.action == "remove":
            shelf.remove()
    except ShelfError as exc:
        print(f"docs: {exc}")
        return 1
    s = shelf.status()
    if s["installed"]:
        print(f"docs: Python {s['version']}, {s['size'] / 1e6:.0f} MB, {shelf.file}")
    else:
        print("docs: nincs letöltve")
    return 0


def register(commands: Commands) -> None:
    p = commands.add_parser("profile", help="learner profiles: list, export to a file, import on another computer")
    p.add_argument("action", choices=["list", "export", "import"])
    p.add_argument("file", nargs="?", help="export: where to write; import: the exported file")
    p.add_argument("--profile", help="export: which learner; import: the name to give")
    p.set_defaults(run=profile)

    p = commands.add_parser("backup", help="learner data: back up, list, restore (outside the repository)")
    p.add_argument("action", choices=["create", "list", "restore"])
    p.add_argument("name", nargs="?", help="with restore: the backup's file name")
    p.add_argument("--profile", help="the learner's name or id; not needed when there is only one")
    p.set_defaults(run=backup)

    p = commands.add_parser("docs", help="offline copy of the Python documentation (download needs network)")
    p.add_argument("action", choices=["status", "download", "remove"])
    p.set_defaults(run=docs)
