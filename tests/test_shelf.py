"""The offline copy of the Python documentation: asked for, checked, kept away from the learner's data (ADR 0027)."""

from __future__ import annotations

import io
import time
import zipfile
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from stacklab.config import Config
from stacklab.server.app import create_app
from stacklab.server.context import PROFILE_HEADER
from stacklab.server.guard import TOKEN_HEADER
from stacklab.storage import shelf

ROOT = Path(__file__).resolve().parents[1]
PAGE = b"<!doctype html><h1>Built-in Types</h1>"
GOOD = {
    "index.html": PAGE,
    "license.html": PAGE,
    "library/stdtypes.html": PAGE,
    "_static/documentation_options.js": b"const DOCUMENTATION_OPTIONS = { VERSION: '3.12.99' };",
    "_images/social_previews/a.png": b"x" * 5000,
    "_sources/index.rst.txt": b"source",
    "tools/setup.exe": b"MZ",
}


def archive(files: dict[str, bytes]) -> bytes:
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, body in files.items():
            z.writestr(f"python-3.12-docs-html/{name}", body)
    return out.getvalue()


class Answer(io.BytesIO):
    def __init__(self, body: bytes, url: str = shelf.ARCHIVE, length: int | None = None) -> None:
        super().__init__(body)
        self.url, self.headers = url, {"Content-Length": str(len(body) if length is None else length)}

    def geturl(self) -> str:
        return self.url


@pytest.fixture
def serve(monkeypatch: pytest.MonkeyPatch) -> Any:
    def use(answer: Any) -> list[str]:
        asked: list[str] = []

        def urlopen(request: Any, timeout: float) -> Any:
            asked.append(request.full_url)
            if isinstance(answer, Exception):
                raise answer
            return answer

        monkeypatch.setattr(shelf.urllib.request, "urlopen", urlopen)
        return asked

    return use


def test_the_copy_holds_the_pages_and_nothing_else(tmp_path: Path, serve: Any) -> None:
    asked = serve(Answer(archive(GOOD)))
    s = shelf.Shelf(tmp_path)
    assert not s.status()["installed"] and s.page("index.html") is None
    s.download()
    assert asked == [shelf.ARCHIVE]
    assert (s.status()["version"], s.status()["busy"]) == ("3.12.99", False)
    assert s.page("library/stdtypes.html") == (PAGE, "text/html; charset=utf-8")
    with zipfile.ZipFile(s.file) as z:
        assert sorted(z.namelist()) == sorted(shelf.REQUIRED)
    assert [f.name for f in s.file.parent.iterdir()] == [s.file.name]
    s.remove()
    assert not s.installed


@pytest.mark.parametrize(
    ("answer", "message"),
    [
        (shelf.urllib.error.URLError("no network"), "nem érhető el"),
        (Answer(b"not a zip"), "hibás"),
        (Answer(archive({"index.html": PAGE})), "nem a várt"),
        (Answer(archive(GOOD), length=10**7), "félbeszakadt"),
        (Answer(archive(GOOD), url="https://example.org/docs.zip"), "másik címre"),
    ],
)
def test_a_failed_download_keeps_the_old_copy(tmp_path: Path, serve: Any, answer: Any, message: str) -> None:
    s = shelf.Shelf(tmp_path)
    s.file.parent.mkdir(parents=True)
    s.file.write_bytes(b"old")
    serve(answer)
    with pytest.raises(shelf.ShelfError, match=message):
        s.download()
    assert s.file.read_bytes() == b"old" and len(list(s.file.parent.iterdir())) == 1


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    packs = {"P": ROOT / "content" / "packs" / "P"}
    cfg = Config(repo_root=ROOT, config_file=None, pack_roots=packs, userdata=tmp_path)
    c = TestClient(create_app(ROOT, cfg, None, 8765, token="t"), base_url="http://127.0.0.1:8765")  # noqa: S106
    c.headers[TOKEN_HEADER] = "t"
    c.headers[PROFILE_HEADER] = c.post("/api/profiles", json={"name": "Teszt"}).json()["id"]
    return c


def test_the_app_downloads_only_when_asked_and_isolates_the_pages(client: TestClient, serve: Any) -> None:
    asked = serve(Answer(archive(GOOD)))
    assert client.get("/api/chapters/P1").json()["shelf"] is None
    assert client.get(shelf.PAGES + "index.html").status_code == 404
    assert client.get("/api/docs").json()["installed"] is False and asked == []

    assert client.post("/api/docs").status_code == 200
    for _ in range(100):
        if not client.get("/api/docs").json()["busy"]:
            break
        time.sleep(0.05)
    assert client.get("/api/docs").json()["installed"], client.get("/api/docs").json()
    assert client.get("/api/chapters/P1").json()["shelf"] == {"source": shelf.SOURCE, "pages": shelf.PAGES}

    page = client.get(shelf.PAGES + "library/stdtypes.html")
    assert page.status_code == 200 and page.content == PAGE
    policy = page.headers["content-security-policy"]
    # its own scripts may run, but not as this app: "allow-same-origin" would let them read the learner's data
    assert "sandbox" in policy and "allow-same-origin" not in policy and "http" not in policy
    assert client.get(shelf.PAGES).content == PAGE
    assert client.get(shelf.PAGES + shelf.FIRST_SCRIPT).content.startswith(shelf.MEMORY_STORAGE)
    # another origin may read these pages, and nothing else of the app
    assert page.headers["access-control-allow-origin"] == "*"
    assert "access-control-allow-origin" not in client.get("/api/docs", headers={"Origin": "null"}).headers
    assert client.get(shelf.PAGES + "tools/setup.exe").status_code == 404
    assert client.get(shelf.PAGES + "..%2f..%2fpyproject.toml").status_code == 404

    assert client.delete("/api/docs").status_code == 200
    assert client.get(shelf.PAGES + "index.html").status_code == 404
