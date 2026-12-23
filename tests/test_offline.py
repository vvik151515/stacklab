"""Learning works on this machine alone: no external service, no request to the internet (docs/guide/network.md)."""

from __future__ import annotations

import re
import socket
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from stacklab.config import Config
from stacklab.server.app import create_app
from stacklab.server.context import PROFILE_HEADER
from stacklab.server.guard import TOKEN_HEADER

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "engine" / "stacklab"
LOCAL = ("127.0.0.1", "::1", "localhost")

# Who may open a connection, and why. A new line here belongs in docs/guide/network.md too.
NETWORK_CODE = {
    "gh/repo_check.py",  # before a push: is the repository still private?
    "qa/sources.py",  # `stacklab sources check`, run by the maintainer
    "storage/shelf.py",  # the Python documentation, when the learner asks for it
    "storage/copies.py",  # asks the local port whether the app is already running
}


@pytest.fixture
def no_internet(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Every address other than this machine fails, and is written down."""
    tried: list[str] = []
    connect, resolve = socket.socket.connect, socket.getaddrinfo

    def guarded_connect(self: socket.socket, address: Any) -> None:
        if isinstance(address, tuple) and address[0] not in LOCAL:
            tried.append(str(address[0]))
            raise OSError("no internet in this test")
        connect(self, address)

    def guarded_resolve(host: Any, *args: Any, **kw: Any) -> Any:
        if host not in (*LOCAL, None):
            tried.append(str(host))
            raise socket.gaierror("no internet in this test")
        return resolve(host, *args, **kw)

    monkeypatch.setattr(socket.socket, "connect", guarded_connect)
    monkeypatch.setattr(socket, "getaddrinfo", guarded_resolve)
    return tried


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text("<!doctype html>", encoding="utf-8")
    packs = {"P": ROOT / "content" / "packs" / "P"}
    cfg = Config(repo_root=ROOT, config_file=None, pack_roots=packs, userdata=tmp_path / "userdata")
    c = TestClient(create_app(ROOT, cfg, dist, 8765, token="t"), base_url="http://127.0.0.1:8765")  # noqa: S106
    c.headers[TOKEN_HEADER] = "t"
    c.headers[PROFILE_HEADER] = c.post("/api/profiles", json={"name": "Teszt"}).json()["id"]
    return c


def test_the_guard_of_this_test_works(no_internet: list[str]) -> None:
    with pytest.raises(OSError):
        socket.create_connection(("example.org", 443), timeout=1)
    assert no_internet == ["example.org"]


def test_a_learning_session_needs_no_internet(client: TestClient, no_internet: list[str]) -> None:
    assert client.get("/api/library").status_code == 200
    assert client.get("/api/chapters/P1").json()["id"] == "P1"
    ran = client.post("/api/run", json={"code": "print(6 * 7)"})
    assert ran.status_code == 200 and "42" in ran.text
    assert client.post("/api/trace", json={"code": "x = 1"}).status_code == 200
    assert client.post("/api/check/P1/gy-uptime", json={"code": "print(1)"}).status_code == 200
    solved = {"chapter": "P1", "item": "gy-uptime", "kind": "check", "payload": {"passed": True}}
    assert client.post("/api/events", json=solved).status_code == 200
    drawn = client.post("/api/situations/draw", json={})
    assert drawn.status_code == 200, drawn.text
    for path in ("knowledge", "next", "review", "assessment/P1", "feedback", "backups", "docs"):
        assert client.get(f"/api/{path}").status_code == 200, path
    assert client.post("/api/backups").status_code == 200
    assert client.get("/api/export/P1.docx").status_code == 200
    assert no_internet == []


def test_the_browser_may_only_talk_to_this_server(client: TestClient) -> None:
    policy = client.get("/").headers["content-security-policy"]
    assert "default-src 'self'" in policy
    assert not re.search(r"https?:|\*|unsafe-eval", policy)


def test_only_known_modules_can_open_a_connection() -> None:
    client_code = re.compile(
        r"^\s*(?:import|from)\s+(?:urllib\.request|urllib\.error|http\.client|socket|ssl|ftplib|smtplib|requests|httpx|aiohttp)\b",
        re.M,
    )
    found = {
        f.relative_to(ENGINE).as_posix()
        for f in ENGINE.rglob("*.py")
        if client_code.search(f.read_text(encoding="utf-8"))
    }
    assert found == NETWORK_CODE


def test_the_page_loads_nothing_from_elsewhere() -> None:
    files = [ROOT / "web" / "index.html", *(ROOT / "web" / "src").rglob("*.*")]
    for f in files:
        if f.suffix in (".ts", ".tsx", ".css", ".html"):
            urls = re.findall(r"https?://[^\s\"'`)<]+", f.read_text(encoding="utf-8"))
            assert [u for u in urls if not u.startswith("http://www.w3.org/")] == [], f


def test_starting_the_app_keeps_uv_offline() -> None:
    launcher = (ROOT / "StackLab.cmd").read_bytes()
    assert launcher.isascii() and b"chcp" not in launcher  # otherwise cmd.exe loses its place in the file
    lines = launcher.decode().splitlines()
    runs = [x.strip() for x in lines if x.strip().startswith("uv run")]
    assert len(runs) == 2 and all("--frozen --offline" in x for x in runs)
