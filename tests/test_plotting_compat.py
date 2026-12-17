"""Rendering checks for the Bokeh-compatible plotting layer."""

from __future__ import annotations

import numpy as np

from stellar_rbef.plotting import rbef_compat


def _render(**line_kwargs):
    p = rbef_compat.figure(width=400, height=300)
    p.line(np.arange(10), np.arange(10) ** 2, **line_kwargs)
    return p.render()


def test_no_empty_legend_box():
    fig, ax = _render()
    assert ax.get_legend() is None


def test_legend_kept_when_labelled():
    fig, ax = _render(legend_label="curve")
    assert ax.get_legend() is not None


def test_ticks_on_four_sides_with_minor_ticks():
    fig, ax = _render()
    fig.canvas.draw()
    assert ax.xaxis.get_ticks_position() == "default"  # bottom and top
    assert ax.yaxis.get_ticks_position() == "default"  # left and right
    assert len(ax.xaxis.get_minorticklocs()) > 0
    assert len(ax.yaxis.get_minorticklocs()) > 0
