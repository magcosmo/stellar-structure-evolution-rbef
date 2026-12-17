"""Tests for scripts/kippenhahn_history.py (history.data only)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("kippenhahn_history", ROOT / "scripts" / "kippenhahn_history.py")
kh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kh)


def test_tracks_follow_regions_across_columns():
    # a region that moves from the second to the first column keeps one track
    rows = [[(0.0, 10.0), (17.0, 20.0)], [(0.0, 5.0), (16.0, 21.0)], [(15.5, 21.5)]]
    tracks = kh._tracks(rows)
    shell = [tr for tr in tracks if tr["bot"][0] > 10]
    assert len(shell) == 1 and shell[0]["rows"] == [0, 1, 2]
    core = [tr for tr in tracks if tr["bot"][0] == 0.0]
    assert len(core) == 1 and core[0]["rows"] == [0, 1]


def test_history_milestones():
    header, h = kh.read_history(kh.DEFAULT_HISTORY)
    assert len(h["model_number"]) == 333 and int(h["model_number"][-1]) == 1660
    i_tams = int(np.argmax(h["center_h1"] < kh.TAMS_XC))
    after_tams_kyr = (h["star_age"][-1] - h["star_age"][i_tams]) / 1e3
    assert 4.5 < after_tams_kyr < 4.9
    assert float(header["burn_min2"]) == 1000.0


def test_figure_is_written(tmp_path):
    output = kh.make_figure(kh.DEFAULT_HISTORY, tmp_path / "kippenhahn.pdf")
    assert output.read_bytes().startswith(b"%PDF-")
