from pathlib import Path

import pytest

from stellar_rbef.io import validate_mesa_logs, validate_mist_root


def test_mist_missing(tmp_path):
    with pytest.raises(FileNotFoundError, match="STELLAR_RBEF_MIST_DATA"):
        validate_mist_root(tmp_path / "missing")


def test_mesa_minimal_fixture(tmp_path):
    (tmp_path / "history.data").write_text("synthetic parser fixture; not scientific data")
    assert validate_mesa_logs(tmp_path) == tmp_path


def test_mesa_profiles_missing(tmp_path):
    (tmp_path / "history.data").write_text("synthetic parser fixture; not scientific data")
    with pytest.raises(FileNotFoundError, match="profiles are intentionally not included"):
        validate_mesa_logs(tmp_path, require_profiles=True)
