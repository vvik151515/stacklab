"""Starting the learning app: ``serve`` and ``learn``."""

from __future__ import annotations

import argparse
import subprocess
import webbrowser

from stacklab.cli.common import Commands, Course
from stacklab.storage import copies


def serve(args: argparse.Namespace) -> int:
    import uvicorn

    from stacklab.server.app import create_app

    course = Course.here()
    dist = course.root / "web" / "dist"
    if not (dist / "index.html").is_file():
        print("serve: the web reader is not built yet; run: npm --prefix web ci; npm --prefix web run build")
        return 2
    app = create_app(course.root, course.config, dist, args.port)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"StackLab: {url}  (stop with Ctrl+C)")
    if args.open:
        webbrowser.open(url)
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")
    return 0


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
    print(f"StackLab: starting from the {what}")
    return subprocess.run(command, cwd=folder, check=False).returncode


def register(commands: Commands) -> None:
    p = commands.add_parser("serve", help="start the local web reader on 127.0.0.1")
    p.add_argument("--port", type=int, default=copies.PORT)
    p.add_argument("--open", action="store_true", help="open the browser")
    p.set_defaults(run=serve)

    p = commands.add_parser("learn", help="start the learning app: the stable copy if installed, else this checkout")
    p.set_defaults(run=learn)
