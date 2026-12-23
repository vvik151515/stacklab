"""Starting the learning app (``serve``, ``learn``), and packing it for a release (``package``)."""

from __future__ import annotations

import argparse
import subprocess
import webbrowser
from pathlib import Path

from stacklab import release
from stacklab.cli.common import Commands, Course
from stacklab.storage import copies


def serve(args: argparse.Namespace) -> int:
    import uvicorn

    from stacklab.server.app import create_app

    course = Course.here()
    dist = course.root / "web" / "dist"
    if not (dist / "index.html").is_file():
        print(
            "serve: a webes felület még nincs kész; ezek készítik el: npm --prefix web ci; npm --prefix web run build"
        )
        return 2
    app = create_app(course.root, course.config, dist, args.port)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"StackLab: {url}  (leállítás: Ctrl+C)")
    if args.open:
        webbrowser.open(url)
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")
    return 0


def _page_ready(root: Path) -> bool:
    """Builds the page before the first start, and when its source is newer."""
    if copies.web_is_built(root):
        return True
    print("StackLab: elkészítem a webes felületet, ez egy-két percig tarthat.")
    try:
        copies.build_web(root)
    except copies.CopyError as exc:
        print(f"StackLab: a webes felület most nem készült el.\n{exc}")
        if (root / "web" / "dist" / "index.html").is_file():
            print("StackLab: a korábban elkészült felülettel indulok.")
            return True
        print("StackLab: Node.js 24 kell hozzá (https://nodejs.org/). A kiadások letölthető csomagjában már kész.")
        return False
    return True


def learn(_: argparse.Namespace) -> int:
    course = Course.here()
    newer = copies.pending_release(course.config, course.root)
    if copies.is_running():
        print("StackLab: már fut egy másik ablakban, megnyitom a böngészőben.")
        if newer:
            print(f"StackLab: új kiadás is van ({newer}). Zárd be azt az ablakot, és indítsd újra a programot.")
        webbrowser.open(f"http://127.0.0.1:{copies.PORT}/")
        return 0
    if newer:
        print(f"StackLab: új kiadás érkezett ({newer}). Frissítek, ez egy-két percig tarthat.")
        try:
            copies.update_stable(course.config, course.root)
        except copies.CopyError as exc:
            print(f"StackLab: a frissítés most nem sikerült, a korábbi változat indul.\n{exc}")
    command, folder, what = copies.learn_command(course.config, course.root)
    if folder == course.root and not _page_ready(course.root):
        return 2
    print(f"StackLab: innen indul: {what}")
    return subprocess.run(command, cwd=folder, check=False).returncode


def package(args: argparse.Namespace) -> int:
    root = Course.here().root
    try:
        made = release.package(root, args.to or root / "dist")
    except release.NotReady as exc:
        print(f"package: {exc}")
        return 1
    print(f"package: {made} ({made.stat().st_size / 1_000_000:.1f} MB)")
    return 0


def register(commands: Commands) -> None:
    p = commands.add_parser("serve", help="start the local web reader on 127.0.0.1")
    p.add_argument("--port", type=int, default=copies.PORT)
    p.add_argument("--open", action="store_true", help="open the browser")
    p.set_defaults(run=serve)

    p = commands.add_parser("learn", help="start the learning app: the stable copy if installed, else this checkout")
    p.set_defaults(run=learn)

    p = commands.add_parser("package", help="write the download of a release: the committed files and the built page")
    p.add_argument("--to", type=Path, help="folder of the zip (default: dist/)")
    p.set_defaults(run=package)
