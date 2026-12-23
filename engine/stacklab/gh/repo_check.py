"""Pre-push guard: refuse to push unless the GitHub repository is provably the expected one.

An unauthenticated 404 is not proof: a wrong name, a deleted repository or
missing access look the same. So we query the API with the user's own token
and require HTTP 200, the expected ``full_name`` and owner, the visibility and
the id recorded in ``.stacklab/local/repo.json`` and a matching ``origin`` push
URL. Anything else blocks. The expected visibility is private unless the owner
has written ``"visibility": "public"`` there (ADR 0042).

Standard library only, so the git hook runs without the virtual environment.
The token (Git Credential Manager locally, ``$STACKLAB_GITHUB_TOKEN`` in CI)
stays in memory and is never printed or passed on a command line.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

API_ROOT = "https://api.github.com"
# The repository's identity is local configuration and is not committed
# (ADR 0010). `.stacklab/repo.example.json` shows the format.
CONFIG_RELPATH = Path(".stacklab") / "local" / "repo.json"
VISIBILITIES = ("private", "public")


class ConfigMissing(Exception):
    pass


class ConfigInvalid(Exception):
    pass


@dataclass
class Expected:
    """What the repository must look like for a push to be allowed."""

    full_name: str
    repo_id: int | None  # None only before the id has been recorded once
    visibility: str = "private"

    @property
    def owner(self) -> str:
        return self.full_name.split("/", 1)[0]


@dataclass
class CheckResult:
    ok: bool
    reasons: list[str] = field(default_factory=list)
    facts: dict[str, Any] = field(default_factory=dict)


def evaluate(status: int | None, body: Any, expected: Expected, push_url: str | None) -> CheckResult:
    """Pure decision function: given the API answer, may we push?

    ``status`` is None when the request itself failed (network error).
    """
    reasons: list[str] = []
    facts: dict[str, Any] = {"http_status": status}

    if status is None:
        return CheckResult(
            False, [f"API request failed (network error) - cannot prove the repository is {expected.visibility}"], facts
        )
    if status != 200:
        hint = {
            401: "credentials rejected",
            403: "forbidden or rate limited",
            404: "not found with these credentials (wrong name, deleted, or no access)",
        }.get(status, "unexpected status")
        return CheckResult(False, [f"HTTP {status}: {hint}"], facts)
    if not isinstance(body, dict):
        return CheckResult(False, ["response body is not a JSON object"], facts)

    full_name = body.get("full_name")
    owner = body.get("owner")
    owner_login = owner.get("login") if isinstance(owner, dict) else None
    private = body.get("private")
    visibility = body.get("visibility")
    repo_id = body.get("id")
    facts.update(
        full_name=full_name,
        owner_login=owner_login,
        private=private,
        visibility=visibility,
        id=repo_id,
    )

    if full_name != expected.full_name:
        reasons.append(f"full_name is {full_name!r}, expected {expected.full_name!r}")
    if owner_login != expected.owner:
        reasons.append(f"owner.login is {owner_login!r}, expected {expected.owner!r}")
    expected_private = expected.visibility == "private"
    if private is not expected_private:
        reasons.append(f"private is {private!r}, expected {expected_private}")
    if visibility != expected.visibility:
        reasons.append(f"visibility is {visibility!r}, expected {expected.visibility!r}")
    if not isinstance(repo_id, int) or isinstance(repo_id, bool):
        reasons.append("id is missing or not an integer")
    elif expected.repo_id is None:
        reasons.append("repository id has not been recorded yet (run with --record-id after reviewing the facts)")
    elif repo_id != expected.repo_id:
        reasons.append(f"id is {repo_id}, recorded id is {expected.repo_id} (repository replaced or renamed?)")

    if push_url is None or not _url_points_to(push_url, expected.full_name):
        reasons.append(f"origin push URL {push_url!r} does not point to {expected.full_name}")

    return CheckResult(not reasons, reasons, facts)


def _url_points_to(url: str, full_name: str) -> bool:
    u = url.strip().lower().rstrip("/")
    if u.endswith(".git"):
        u = u[:-4]
    target = full_name.lower()
    return u in (f"https://github.com/{target}", f"git@github.com:{target}", f"ssh://git@github.com/{target}")


# --- side-effecting helpers -------------------------------------------------


def get_token() -> str | None:
    """Ask Git Credential Manager for the github.com credential (memory only)."""
    try:
        proc = subprocess.run(
            ["git", "credential", "fill"],
            input="protocol=https\nhost=github.com\n\n",
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    for line in proc.stdout.splitlines():
        if line.startswith("password="):
            token = line[len("password=") :].strip()
            return token or None
    return None


def fetch_repo(full_name: str, token: str, timeout: float = 15.0) -> tuple[int | None, Any]:
    req = urllib.request.Request(  # noqa: S310 (fixed https API URL)
        f"{API_ROOT}/repos/{full_name}",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "stacklab-repo-check",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed https URL)
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        return None, None


def git_push_url(repo_root: Path) -> str | None:
    proc = subprocess.run(
        ["git", "remote", "get-url", "--push", "origin"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.stdout.strip() if proc.returncode == 0 else None


def config_path(repo_root: Path) -> Path:
    env = os.environ.get("STACKLAB_REPO_CONFIG")
    return Path(env) if env else repo_root / CONFIG_RELPATH


def load_expected(repo_root: Path) -> Expected:
    path = config_path(repo_root)
    if not path.is_file():
        raise ConfigMissing(f"{path} not found; copy .stacklab/repo.example.json there and set full_name")
    data = json.loads(path.read_text(encoding="utf-8"))
    visibility = data.get("visibility", "private")
    if visibility not in VISIBILITIES:
        raise ConfigInvalid(f"{path}: visibility is {visibility!r}, it must be 'private' or 'public'")
    return Expected(full_name=data["full_name"], repo_id=data.get("id"), visibility=visibility)


def record_id(repo_root: Path, repo_id: int) -> None:
    path = config_path(repo_root)
    data = json.loads(path.read_text(encoding="utf-8"))
    data["id"] = repo_id
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def run(repo_root: Path, record: bool = False) -> CheckResult:
    try:
        expected = load_expected(repo_root)
    except (ConfigMissing, ConfigInvalid) as e:
        return CheckResult(False, [str(e)], {})
    # In CI the workflow passes its own short-lived token; locally we ask GCM.
    token = os.environ.get("STACKLAB_GITHUB_TOKEN") or get_token()
    if token is None:
        return CheckResult(False, ["no github.com credential available from git credential manager"], {})
    status, body = fetch_repo(expected.full_name, token)
    del token
    result = evaluate(status, body, expected, git_push_url(repo_root))
    if record and expected.repo_id is None and status == 200:
        only_missing_id = [r for r in result.reasons if not r.startswith("repository id has not been recorded")]
        if not only_missing_id and isinstance(result.facts.get("id"), int):
            record_id(repo_root, result.facts["id"])
            result = evaluate(status, body, load_expected(repo_root), git_push_url(repo_root))
    return result


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Verify the GitHub repository before pushing.")
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--record-id", action="store_true", help="record the repository id on first verified run")
    args = parser.parse_args(argv)

    result = run(args.repo_root.resolve(), record=args.record_id)
    print("repo-check facts:", json.dumps(result.facts, ensure_ascii=False))
    if result.ok:
        print(f"repo-check: OK - repository verified {result.facts['visibility']}")
        return 0
    print("repo-check: BLOCKED")
    for reason in result.reasons:
        print("  -", reason)
    return 1


if __name__ == "__main__":
    sys.exit(main())
