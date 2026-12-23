# Runs inside the sandbox, in one of two modes (ADR 0029):
#   build <folder>  runs script.py, which fills the folder: a starting point or a sample solution
#   check <folder>  runs every check_*(folder) of script.py and prints the results as JSON
import importlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, NamedTuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I leaves it out; this folder is ours


class Run(NamedTuple):
    code: int
    out: str
    err: str


class Folder:
    """The learner's project folder (a copy of it), with what a check or a build script needs."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._commits = 0

    def exists(self, name: str) -> bool:
        return (self.path / name).exists()

    def files(self, pattern: str = "**/*") -> list[str]:
        """Relative paths with forward slashes, without Git's own folder."""
        found = (p.relative_to(self.path) for p in self.path.glob(pattern) if p.is_file())
        return sorted(p.as_posix() for p in found if ".git" not in p.parts)

    def read(self, name: str) -> str:
        if not (self.path / name).is_file():
            raise AssertionError(f"nincs ilyen fájl a mappában: {name}")
        try:
            return (self.path / name).read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            raise AssertionError(f"a(z) {name} nem UTF-8 kódolású; mentsd el újra UTF-8 kódolással") from None

    def run(self, program: str, *args: str, stdin: str = "", cwd: str = ".") -> Run:
        """Run a Python program of the folder, as the learner does it in the terminal."""
        if not (self.path / cwd / program).is_file():
            raise AssertionError(f"nincs ilyen program a mappában: {program}")
        try:
            done = subprocess.run(  # noqa: S603 - the learner's own program
                [sys.executable, "-X", "utf8", program, *args],
                cwd=self.path / cwd,
                input=stdin,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=5,
                check=False,
            )
        except subprocess.TimeoutExpired:
            raise AssertionError(f"a(z) {program} 5 másodperc alatt sem fejeződött be") from None
        return Run(done.returncode, done.stdout, done.stderr)

    def git(self, *args: str, check: bool = True) -> str:
        done = subprocess.run(  # noqa: S603
            ["git", *args],  # noqa: S607 - the Git on the learner's PATH
            cwd=self.path,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=20,
            check=False,
        )
        if check and done.returncode:
            raise AssertionError(f"git {' '.join(args)}: {done.stderr.strip() or done.stdout.strip()}")
        return done.stdout.rstrip("\n")

    def need_repo(self) -> None:
        """The folder itself is a repository, not only a folder above it."""
        if not (self.path / ".git").exists():
            raise AssertionError("ez a mappa még nem Git-repó: nincs benne .git; a git init a projekt mappájában kell")

    # --- for build scripts ---

    def write(self, name: str, text: str) -> None:
        target = self.path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text.strip("\n") + "\n" if text.strip() else text, encoding="utf-8", newline="\n")

    def replace(self, name: str, old: str, new: str) -> None:
        text = self.read(name)
        if text.count(old) != 1:
            raise ValueError(f"{name}: {old!r} occurs {text.count(old)} times")
        (self.path / name).write_text(text.replace(old, new), encoding="utf-8", newline="\n")

    def remove(self, name: str) -> None:
        (self.path / name).unlink()

    def commit(self, message: str, *names: str) -> None:
        """Commit the named files, or everything, an hour after the last one, so the history is always the same."""
        self._commits += 1
        day, hour = divmod(8 + self._commits, 24)
        os.environ["GIT_AUTHOR_DATE"] = os.environ["GIT_COMMITTER_DATE"] = f"2027-03-{1 + day:02}T{hour:02}:00:00+0100"
        self.git("add", *(names or ("-A",)))
        self.git("commit", "-m", message)


def _check(folder: Folder) -> dict[str, Any]:
    checks = importlib.import_module("script")
    results = []
    for name in [n for n in vars(checks) if n.startswith("check_")]:  # in file order
        fn = getattr(checks, name)
        entry = {"name": name, "title": (fn.__doc__ or name).strip().splitlines()[0], "passed": False, "message": ""}
        try:
            note = fn(folder)  # what the check saw, for the learner to judge
            entry.update(passed=True, message=note if isinstance(note, str) else "")
        except AssertionError as exc:
            entry["message"] = str(exc)
        except Exception as exc:
            entry["message"] = f"{type(exc).__name__}: {exc}"
        results.append(entry)
    return {"loaded": True, "load_error": None, "stdout": "", "checks": results}


mode, where = sys.argv[1:]
target = Folder(Path(where))
if mode == "check":
    print(json.dumps(_check(target), ensure_ascii=False))
else:
    script = (Path(__file__).parent / "script.py").read_text(encoding="utf-8")
    exec(compile(script, "script.py", "exec"), {"folder": target})  # noqa: S102 - chapter content
