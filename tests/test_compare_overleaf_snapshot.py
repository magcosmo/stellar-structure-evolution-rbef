"""Tests for the read-only Overleaf snapshot comparator."""

from __future__ import annotations

import zipfile
from pathlib import Path

from tools.compare_overleaf_snapshot import compare


def make_zip(path: Path, files: dict[str, str]) -> None:
    with zipfile.ZipFile(path, "w") as archive:
        for name, content in files.items():
            archive.writestr(name, content)


def test_equal_organized_manuscript(tmp_path: Path) -> None:
    manuscript = tmp_path / "manuscript"
    (manuscript / "figures").mkdir(parents=True)
    (manuscript / "supporting_files").mkdir()
    (manuscript / "main.tex").write_text("main", encoding="utf-8")
    (manuscript / "figures" / "figure.pdf").write_text("figure", encoding="utf-8")
    (manuscript / "supporting_files" / "aa.cls").write_text("class", encoding="utf-8")
    archive = tmp_path / "snapshot.zip"
    make_zip(archive, {"main.tex": "main", "figure.pdf": "figure", "aa.cls": "class"})
    assert compare(archive, manuscript) == 0


def test_difference_returns_one(tmp_path: Path) -> None:
    manuscript = tmp_path / "manuscript"
    manuscript.mkdir()
    (manuscript / "main.tex").write_text("repository", encoding="utf-8")
    archive = tmp_path / "snapshot.zip"
    make_zip(archive, {"main.tex": "overleaf"})
    assert compare(archive, manuscript) == 1


def test_invalid_input_returns_two(tmp_path: Path) -> None:
    manuscript = tmp_path / "manuscript"
    manuscript.mkdir()
    assert compare(tmp_path / "missing.zip", manuscript) == 2


def test_unsafe_archive_returns_two(tmp_path: Path) -> None:
    manuscript = tmp_path / "manuscript"
    manuscript.mkdir()
    archive = tmp_path / "unsafe.zip"
    make_zip(archive, {"../escape.tex": "unsafe"})
    assert compare(archive, manuscript) == 2

