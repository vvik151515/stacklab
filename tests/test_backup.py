"""Learner-data backups: a consistent copy, a restore that can be undone, nothing outside the backup folder."""

from __future__ import annotations

from pathlib import Path

import pytest

from stacklab.storage import backup
from stacklab.storage.store import Store


@pytest.fixture
def db(tmp_path: Path) -> Path:
    path = tmp_path / "userdata" / "stacklab.sqlite"
    s = Store(path)
    s.add_event("P1", "k1", "answer", {"correct": True})
    s.save_feedback("P1", "valtozok", "Változók", "a" * 64, "clear", None, [], "")
    return path


def test_create_list_and_restore(db: Path) -> None:
    first = backup.create(db)
    assert first["counts"] == {"events": 1, "code": 0, "feedback": 1}
    Store(db).add_event("P1", "k2", "answer", {"correct": False})
    restored = backup.restore(db, first["name"])
    assert restored["counts"]["events"] == 1
    names = [b["name"] for b in backup.list_backups(db)]
    assert first["name"] in names
    assert restored["before"] in names  # the state before the restore is kept, so the restore can be undone
    assert backup.restore(db, restored["before"])["counts"]["events"] == 2


@pytest.mark.parametrize(
    "name", ["../stacklab.sqlite", "x.sqlite", "stacklab-2026-12-22T03-14-07Z-manual.sqlite/../../a"]
)
def test_restore_refuses_other_files(db: Path, name: str) -> None:
    with pytest.raises(backup.BackupError):
        backup.restore(db, name)


def test_restore_refuses_a_file_that_is_not_a_learner_database(db: Path) -> None:
    backup.folder(db).mkdir(parents=True, exist_ok=True)
    bad = backup.folder(db) / "stacklab-2026-12-22T03-14-07Z-manual.sqlite"
    bad.write_bytes(b"not a database at all, just text" * 10)
    with pytest.raises(backup.BackupError, match="not a learner database"):
        backup.restore(db, bad.name)
    assert Store(db).progress("P1")["items"]["k1"]["attempts"] == 1  # untouched


def test_prune_keeps_the_newest_and_every_pre_restore_copy(db: Path) -> None:
    for _ in range(4):
        backup.create(db)
    backup.restore(db, backup.list_backups(db)[-1]["name"])
    backup.prune(db, keep=2)
    names = [b["name"] for b in backup.list_backups(db)]
    assert sum("-manual" in n for n in names) == 2
    assert sum("-before-restore" in n for n in names) == 1


def test_backups_from_before_the_rename_are_listed_by_age_and_restorable(db: Path) -> None:
    """The project was called Tanoda until v0.3.0; its backups keep that name (ADR 0015)."""
    new = backup.create(db)
    old = backup.folder(db) / "tanoda-2026-12-22T03-31-36Z-auto.sqlite"
    (backup.folder(db) / new["name"]).replace(old)
    Store(db).add_event("P1", "k2", "answer", {"correct": False})
    newest = backup.create(db)["name"]
    listed = backup.list_backups(db)
    assert [b["name"] for b in listed] == [newest, old.name]
    assert listed[1]["created"] == "2026-12-22T03:31:36Z" and listed[1]["reason"] == "auto"
    assert backup.restore(db, old.name)["counts"]["events"] == 1


def test_auto_backup_once_a_day_and_only_with_data(tmp_path: Path, db: Path) -> None:
    assert backup.auto(db) is not None
    assert backup.auto(db) is None  # the last one is recent
    empty = tmp_path / "other" / "stacklab.sqlite"
    Store(empty)
    assert backup.auto(empty) is None
