"""Publish guard: keep private material out of the repository.

Runs on staged content (pre-commit), commit messages (commit-msg), the whole
history (pre-push, CI) and tracked files. Standard library only, so hooks
work without the virtual environment.

Generic rules live here and run everywhere. Patterns that are themselves
private live in an optional JSON file outside the repository
(``<repo>/../private/privacy.local.json`` or ``$STACKLAB_PRIVACY_LOCAL``) and
run locally only.

A single line can be exempted with ``privacy-scan: allow <rule-id> -- <reason>``;
exemptions are always reported.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

MAX_FILE_BYTES = 5 * 1024 * 1024

# Top-level entries that may exist in the repository. Anything else is a finding:
# it usually means something was copied in by mistake.
ALLOWED_TOP_LEVEL = frozenset(
    {
        ".gitignore",
        ".gitattributes",
        ".python-version",
        ".nvmrc",
        ".github",
        ".stacklab",
        "CHANGELOG.md",
        "README.md",
        "StackLab.cmd",  # double-click launcher for learners (C029)
        "pyproject.toml",
        "uv.lock",
        "content",
        "docker",
        "docs",
        "engine",
        "miniagent",
        "scripts",
        "tests",
        "web",
    }
)

FORBIDDEN_SUFFIXES = (".sqlite", ".sqlite3", ".db", ".db-journal", ".pem", ".key", ".p12", ".pfx")
# An archive hides what is in it from every other rule. A layout rule: it describes the current tree, not the history.
ARCHIVE_SUFFIXES = (".zip", ".7z", ".rar", ".tar", ".tgz", ".gz")
FORBIDDEN_NAMES = frozenset({"calls.jsonl", ".env", "config.local.toml", "id_rsa", "id_ed25519"})

ALLOWED_EMAIL_PATTERNS = (
    re.compile(r"^[0-9]+\+[A-Za-z0-9-]+(?:\[bot\])?@users\.noreply\.github\.com$", re.I),
    re.compile(r"^[^@]+@github\.com$", re.I),  # GitHub's own addresses (merges, bot release notes, SSH URL)
    re.compile(r"^noreply@anthropic\.com$", re.I),
    re.compile(r"^[^@]+@example\.(com|org|net)$", re.I),
    re.compile(r"^[^@]+@[^@]+\.example$", re.I),
)

ALLOW_MARKER = re.compile(r"privacy-scan:\s*allow\s+([a-z0-9-]+)\s+--\s+\S")


@dataclass(frozen=True)
class Rule:
    rule_id: str
    pattern: re.Pattern[str]
    description: str
    in_history: bool = True  # False: current tree, staged content and new messages only


GENERIC_RULES: tuple[Rule, ...] = (
    Rule(
        "abs-windows-path",
        re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/][^\s\"'<>|]*"),
        "absolute Windows path (leaks local layout; use repo-relative paths or <PLACEHOLDER>)",
    ),
    Rule(
        "abs-user-home",
        re.compile(r"(?:/home/|/Users/)[A-Za-z0-9._-]+/"),
        "absolute home-directory path",
    ),
    Rule("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"), "GitHub token"),
    Rule("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key id"),
    Rule("openai-style-key", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}"), "API secret key"),
    Rule("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key material"),
    Rule(
        "generic-secret-assignment",
        re.compile(r"(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d)\b\s*[:=]\s*['\"][^'\"\s]{12,}['\"]"),
        "hard-coded secret value",
    ),
    Rule(
        "ai-attribution",
        re.compile(
            r"^\s*Co-Authored-By:\s*Claude\b"
            r"|Generated with \[?Claude Code"
            r"|claude\.ai/code/session|claude\.com/claude-code",
            re.I,
        ),
        "AI attribution or session link (not used in this project)",
    ),
    Rule(
        "raw-model-call",
        re.compile(r"\"body_sha256\"\s*:.*\"messages\"\s*:|\"messages\"\s*:.*\"body_sha256\"\s*:"),
        "raw model-call record (prompt/response log)",
    ),
)

EMAIL_RE = re.compile(r"(?<![A-Za-z0-9._%+\[\]-])[A-Za-z0-9._%+\[\]-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


@dataclass(frozen=True)
class Finding:
    location: str  # e.g. "path:line", "commit <sha> message", "path (file)"
    rule_id: str
    message: str
    suppressed: bool = False


def load_local_rules(repo_root: Path) -> list[Rule]:
    env = os.environ.get("STACKLAB_PRIVACY_LOCAL")
    path = Path(env) if env else repo_root.parent / "private" / "privacy.local.json"
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    rules = []
    for item in data.get("rules", []):
        scope = item.get("scope", "all")
        if scope not in ("all", "tree"):
            raise ValueError(f"local rule {item['id']}: scope must be 'all' or 'tree'")
        rules.append(
            Rule(
                f"local:{item['id']}",
                re.compile(item["pattern"]),
                item.get("description", "local rule"),
                in_history=scope == "all",
            )
        )
    return rules


def _email_allowed(addr: str) -> bool:
    return any(p.match(addr) for p in ALLOWED_EMAIL_PATTERNS)


def scan_text(text: str, where: str, rules: Iterable[Rule]) -> Iterator[Finding]:
    rules = tuple(rules)
    for lineno, line in enumerate(text.splitlines(), start=1):
        allowed_ids = set(ALLOW_MARKER.findall(line))
        loc = f"{where}:{lineno}"
        for rule in rules:
            m = rule.pattern.search(line)
            if m:
                yield Finding(
                    loc, rule.rule_id, f"{rule.description}: {_excerpt(m.group(0))}", rule.rule_id in allowed_ids
                )
        for m in EMAIL_RE.finditer(line):
            if not _email_allowed(m.group(0)):
                yield Finding(
                    loc, "email-address", f"e-mail address: {_excerpt(m.group(0))}", "email-address" in allowed_ids
                )


def _excerpt(s: str, limit: int = 60) -> str:
    # Never echo a full secret back into logs.
    s = s.strip()
    if len(s) > 12:
        return s[:8] + "…" + f"({len(s)} chars)"
    return s[:limit]


def scan_path_name(rel: str, check_layout: bool = True) -> Iterator[Finding]:
    p = PurePosixPath(rel)
    top = p.parts[0] if p.parts else rel
    if check_layout and top not in ALLOWED_TOP_LEVEL:
        yield Finding(f"{rel} (file)", "top-level-not-allowed", f"top-level entry {top!r} is not on the allow-list")
    name = p.name.lower()
    if name in FORBIDDEN_NAMES or name.endswith(FORBIDDEN_SUFFIXES):
        yield Finding(f"{rel} (file)", "forbidden-file", f"file type/name {p.name!r} must not be committed")

    if check_layout and name.endswith(ARCHIVE_SUFFIXES):
        yield Finding(f"{rel} (file)", "archive", f"{p.name!r} is an archive: its content cannot be checked")


def scan_blob(rel: str, data: bytes, rules: Iterable[Rule], check_layout: bool = True) -> Iterator[Finding]:
    yield from scan_path_name(rel, check_layout)
    if len(data) > MAX_FILE_BYTES:
        yield Finding(f"{rel} (file)", "file-too-large", f"{len(data)} bytes > {MAX_FILE_BYTES}")
        return
    if b"\x00" in data[:8192]:
        if data.startswith(b"SQLite format 3"):
            yield Finding(f"{rel} (file)", "forbidden-file", "SQLite database content")
        return  # other binary files: name/size rules only
    yield from scan_text(data.decode("utf-8", errors="replace"), rel, rules)


# --- git integration -----------------------------------------------------------


def _git(repo_root: Path, *args: str, input_bytes: bytes | None = None) -> bytes:
    proc = subprocess.run(["git", *args], cwd=repo_root, input=input_bytes, capture_output=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.decode(errors='replace').strip()}")
    return proc.stdout


def staged_entries(repo_root: Path) -> Iterator[tuple[str, bytes]]:
    names = _git(repo_root, "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").split(b"\x00")
    for raw in names:
        if raw:
            rel = raw.decode()
            yield rel, _git(repo_root, "show", f":{rel}")


def tracked_entries(repo_root: Path) -> Iterator[tuple[str, bytes]]:
    for raw in _git(repo_root, "ls-files", "-z").split(b"\x00"):
        if raw:
            rel = raw.decode()
            path = repo_root / rel
            if path.is_file():
                yield rel, path.read_bytes()


def _blobs(repo_root: Path, shas: list[str]) -> Iterator[tuple[str, bytes]]:
    """The blobs among the given objects, read through one git process."""
    out = _git(repo_root, "cat-file", "--batch", input_bytes="".join(f"{s}\n" for s in shas).encode())
    pos = 0
    for sha in shas:
        end = out.index(b"\n", pos)
        header = out[pos:end].split()
        if len(header) != 3 or header[0].decode() != sha:
            raise RuntimeError(f"git cat-file: unexpected answer for {sha[:10]}")  # unreadable is not clean
        start, size = end + 1, int(header[2])
        if header[1] == b"blob":
            yield sha, out[start : start + size]
        pos = start + size + 1  # git ends every object with a newline


def history_entries(repo_root: Path, rev_range: str = "--all") -> Iterator[tuple[str, bytes]]:
    """Every blob reachable in the given commits, plus every commit message."""
    try:
        objects = _git(repo_root, "rev-list", "--objects", rev_range).decode().splitlines()
    except RuntimeError:
        return  # no commits yet
    paths: dict[str, str] = {}
    for line in objects:
        sha, _, path = line.partition(" ")
        if path:
            paths.setdefault(sha, path)
    for sha, data in _blobs(repo_root, list(paths)):
        yield paths[sha], data
    # -z: commits are separated by NUL, which a commit message cannot contain
    log = _git(repo_root, "log", "-z", "--format=%H%n%an <%ae>%n%cn <%ce>%n%B", rev_range)
    for record in log.split(b"\x00"):
        if record:
            commit, _, msg = record.partition(b"\n")
            yield f"commit {commit.decode()[:10]} message/author", msg


def scan_entries(entries: Iterable[tuple[str, bytes]], rules: list[Rule], check_layout: bool = True) -> list[Finding]:
    """``check_layout`` applies the top-level allow-list. It describes the current
    tree, so history scans turn it off: files removed earlier are not findings."""
    findings: list[Finding] = []
    for rel, data in entries:
        if rel.startswith("commit "):  # commit text, not a file: no path rules
            findings.extend(scan_text(data.decode("utf-8", errors="replace"), rel, rules))
        else:
            findings.extend(scan_blob(rel, data, rules, check_layout))
    return findings


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Scan for private material before it is published.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true", help="scan staged content (pre-commit)")
    mode.add_argument("--history", action="store_true", help="scan every blob and commit message (pre-push, audit)")
    mode.add_argument("--message-file", type=Path, help="scan a commit message file (commit-msg hook)")
    parser.add_argument("--range", default="--all", help="revision range for --history (default: all refs)")
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--no-local-rules", action="store_true")
    args = parser.parse_args(argv)

    root = args.repo_root.resolve()
    rules = list(GENERIC_RULES) + ([] if args.no_local_rules else load_local_rules(root))
    if args.message_file:
        entries: Iterable[tuple[str, bytes]] = [("commit message", args.message_file.read_bytes())]
        label = "commit message"
    elif args.staged:
        entries = staged_entries(root)
        label = "staged"
    elif args.history:
        entries = history_entries(root, args.range)
        label = f"history {args.range}"
        # Tree-scoped rules guard what is published from now on; older commits
        # (and their author lines) are an audit question, not a push blocker.
        rules = [r for r in rules if r.in_history]
    else:
        entries = tracked_entries(root)
        label = "tracked files"

    findings = scan_entries(entries, rules, check_layout=not args.history)
    blocking = [f for f in findings if not f.suppressed]
    suppressed = [f for f in findings if f.suppressed]
    local_count = sum(1 for r in rules if r.rule_id.startswith("local:"))
    print(
        f"privacy-scan ({label}; {len(rules)} rules, {local_count} local): "
        f"{len(blocking)} finding(s), {len(suppressed)} suppressed"
    )
    for f in suppressed:
        print(f"  [suppressed] {f.location}: {f.rule_id}")
    for f in blocking:
        print(f"  {f.location}: [{f.rule_id}] {f.message}")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
