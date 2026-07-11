"""Structural tests for repository-relative path configuration."""

from __future__ import annotations

import importlib
from pathlib import Path

import stellar_rbef.paths as paths


def test_project_root_is_repository_root() -> None:
    assert paths.PROJECT_ROOT == Path(__file__).resolve().parents[1]


def test_exported_paths_are_path_objects() -> None:
    names = (
        "PROJECT_ROOT",
        "MANUSCRIPT_DIR",
        "NOTEBOOKS_DIR",
        "DATA_DIR",
        "MIST_DATA_DIR",
        "MESA_DIR",
        "MESA_LOGS_DIR",
        "FIGURES_DIR",
        "ARTICLE_FIGURES_DIR",
        "GENERATED_FIGURES_DIR",
        "DOCS_DIR",
    )
    assert all(isinstance(getattr(paths, name), Path) for name in names)


def test_defaults_do_not_embed_personal_home_path() -> None:
    assert ("/" + "home/") not in Path(paths.__file__).read_text(encoding="utf-8")


def test_environment_overrides(monkeypatch, tmp_path: Path) -> None:
    mist = tmp_path / "external-mist"
    mesa = tmp_path / "external-mesa"
    monkeypatch.setenv("STELLAR_RBEF_MIST_DATA", str(mist))
    monkeypatch.setenv("STELLAR_RBEF_MESA_DATA", str(mesa))
    reloaded = importlib.reload(paths)
    assert reloaded.MIST_DATA_DIR == mist
    assert reloaded.MESA_LOGS_DIR == mesa
    assert reloaded.MESA_DATA_DIR == mesa.parent
    monkeypatch.delenv("STELLAR_RBEF_MIST_DATA")
    monkeypatch.delenv("STELLAR_RBEF_MESA_DATA")
    importlib.reload(paths)
