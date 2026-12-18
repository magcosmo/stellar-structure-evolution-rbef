#!/usr/bin/env python3
"""Kippenhahn diagram of the 50 Msun MESA model built only from ``history.data``.

This script produces Figure 30 of the manuscript. It reads the history file of
the run (by default ``mesa/50Msun_Z002/LOGS/history.data``, or the ``LOGS``
directory given by ``STELLAR_RBEF_MESA_DATA``) and draws, as a function of time,

* the total mass (``star_mass``);
* the two largest convective zones recorded by MESA in each model
  (``conv_mx1_bot/top`` and ``conv_mx2_bot/top``, mass fractions), followed
  from model to model by mass overlap; zones thinner than 0.05 Msun are omitted;
* the regions where the specific nuclear energy generation rate exceeds the
  MESA threshold ``burn_min2`` (``epsnuc_M_2``--``epsnuc_M_3`` and
  ``epsnuc_M_6``--``epsnuc_M_7``, in grams).

Top panel: from the first model (ZAMS, t0 = 1 Myr) to the last model.
Bottom panel: the models after the TAMS, defined as the first model with
central hydrogen mass fraction below ``1e-4``; the horizontal axis is the time
elapsed since that model. Overshooting regions (``mx1``/``mx2``) are not drawn.
No ``profile*.data`` file is needed.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.ticker import AutoMinorLocator, FuncFormatter  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
_LOGS = os.environ.get("STELLAR_RBEF_MESA_DATA")
DEFAULT_HISTORY = (Path(_LOGS).expanduser() if _LOGS else ROOT / "mesa" / "50Msun_Z002" / "LOGS") / "history.data"
DEFAULT_OUTPUT = ROOT / "figures" / "generated" / "kippenhahn_diagram.pdf"

TAMS_XC = 1e-4            # central H mass fraction that defines the TAMS
BURN_COLOR = "#f2a65a"    # eps_nuc > burn_min2
CONV_COLOR = "#1f5fa8"    # convective zones (hatched outline)
TAMS_LINE_COLOR = "0.35"


def read_history(path: Path) -> tuple[dict[str, str], dict[str, np.ndarray]]:
    """Return (header, columns) of a MESA history.data file."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    header = dict(zip(lines[1].split(), lines[2].split()))
    names = lines[5].split()
    data = np.loadtxt(path, skiprows=6)
    if data.ndim != 2 or data.shape[1] != len(names):
        raise ValueError(f"Unexpected history.data layout in {path}")
    return header, {name: data[:, i] for i, name in enumerate(names)}


def _intervals(bots: list[np.ndarray], tops: list[np.ndarray], min_width: float) -> list[list[tuple[float, float]]]:
    """Valid (bottom, top) mass ranges of each model, narrower ones ignored."""
    rows = []
    for i in range(len(bots[0])):
        row = []
        for bot, top in zip(bots, tops):
            b, t = bot[i], top[i]
            if np.isfinite(b) and np.isfinite(t) and t - b >= max(min_width, 1e-9):
                row.append((float(b), float(t)))
        rows.append(row)
    return rows


def _tracks(rows: list[list[tuple[float, float]]]) -> list[dict[str, list]]:
    """Follow each region from one model to the next by mass overlap.

    MESA lists the regions of each model by size, so the same physical region can
    move between columns; following it by overlap keeps it continuous. A region
    absent from one model (for instance, not among the two largest convective
    zones) ends its track, which appears as an interruption in the figure."""
    tracks: list[dict[str, list]] = []
    for i, row in enumerate(rows):
        used: set[int] = set()
        for b, t in sorted(row):
            best, best_overlap = None, 0.0
            for k, tr in enumerate(tracks):
                if k in used or tr["rows"][-1] != i - 1:
                    continue
                pb, pt = tr["bot"][-1], tr["top"][-1]
                overlap = min(t, pt) - max(b, pb)
                if overlap > best_overlap:
                    best, best_overlap = k, overlap
            if best is None:
                tracks.append({"rows": [i], "bot": [b], "top": [t]})
                used.add(len(tracks) - 1)
            else:
                tr = tracks[best]
                tr["rows"].append(i); tr["bot"].append(b); tr["top"].append(t)
                used.add(best)
    return tracks


def burning_regions(h: dict[str, np.ndarray], msun_g: float) -> list[dict[str, list]]:
    """Tracks of the mass ranges (Msun) with eps_nuc > burn_min2 (MESA stores -20 when absent)."""
    bots, tops = [], []
    for bot_col, top_col in (("epsnuc_M_2", "epsnuc_M_3"), ("epsnuc_M_6", "epsnuc_M_7")):
        bot, top = h[bot_col], h[top_col]
        absent = (bot < 0) | (top < 0) | (top <= bot)
        bots.append(np.where(absent, np.nan, bot / msun_g))
        tops.append(np.where(absent, np.nan, top / msun_g))
    return _tracks(_intervals(bots, tops, min_width=0.0))


def convective_zones(h: dict[str, np.ndarray]) -> list[dict[str, list]]:
    """Tracks of the two largest convective zones recorded in each model (Msun).
    Zones thinner than 0.05 Msun (thin surface layers) are not drawn."""
    bots = [h[f"conv_mx{k}_bot"] * h["star_mass"] for k in (1, 2)]
    tops = [h[f"conv_mx{k}_top"] * h["star_mass"] for k in (1, 2)]
    return _tracks(_intervals(bots, tops, min_width=0.05))


def comma(x: float, _pos: int) -> str:
    text = f"{x:g}"
    return text.replace("-", "\u2212").replace(".", ",")


def style_axis(ax) -> None:
    """Closed box with major and minor ticks on the four sides."""
    for spine in ax.spines.values():
        spine.set_visible(True)
    ax.xaxis.set_minor_locator(AutoMinorLocator())
    ax.yaxis.set_minor_locator(AutoMinorLocator())
    ax.tick_params(which="both", top=True, right=True)
    ax.xaxis.set_major_formatter(FuncFormatter(comma))
    ax.yaxis.set_major_formatter(FuncFormatter(comma))


def draw_panel(ax, x, h, burn, conv, sel) -> None:
    for tracks, style in ((burn, dict(facecolor=BURN_COLOR, edgecolor="none", linewidth=0, zorder=1)),
                          (conv, dict(facecolor="none", edgecolor=CONV_COLOR, hatch="///", linewidth=1.0, zorder=2))):
        for tr in tracks:
            rows = [r for r in tr["rows"] if sel[r]]
            if len(rows) < 2:
                continue
            keep = [j for j, r in enumerate(tr["rows"]) if sel[r]]
            ax.fill_between(x[rows], np.array(tr["bot"])[keep], np.array(tr["top"])[keep], **style)
    ax.plot(x[sel], h["star_mass"][sel], color="black", linewidth=1.8, zorder=3)


def make_figure(history: Path, output: Path) -> Path:
    header, h = read_history(history)
    msun_g = float(header.get("msun", 1.9884098706980504e33))
    t_myr = h["star_age"] / 1e6
    i_tams = int(np.argmax(h["center_h1"] < TAMS_XC))
    if not h["center_h1"][i_tams] < TAMS_XC:
        raise ValueError("The run does not reach the TAMS (center_h1 < 1e-4).")
    t_since_tams_kyr = (h["star_age"] - h["star_age"][i_tams]) / 1e3
    burn, conv = burning_regions(h, msun_g), convective_zones(h)

    # fixed settings, so that the figure does not depend on the local Matplotlib configuration
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.labelsize": 9,
                         "axes.titlesize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 8, "hatch.linewidth": 1.0, "pdf.fonttype": 42,
                         "mathtext.fontset": "dejavusans", "text.hinting": "no_hinting",
                         "figure.dpi": 200})
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.5, 5.3))

    every = np.ones_like(t_myr, dtype=bool)
    draw_panel(ax1, t_myr, h, burn, conv, every)
    ax1.axvline(t_myr[i_tams], color=TAMS_LINE_COLOR, linestyle=":", linewidth=0.9, zorder=4)
    # the TAMS (5.231 Myr) and the last model (5.236 Myr) are 0.2 pt apart at this scale,
    # so the TAMS line falls on the right edge of the panel
    ax1.set_xlim(round(t_myr[0], 3), t_myr[-1])
    ax1.set_ylim(0, 1.06 * h["star_mass"][0])
    ax1.text(t_myr[i_tams] - 0.04, 0.985 * ax1.get_ylim()[1], "TAMS", ha="right", va="top")
    ax1.set_xlabel("Idade atribuída, t (Myr)")
    ax1.set_ylabel(r"Massa (M$_\odot$)")
    ax1.set_title("Da ZAMS ao último modelo", loc="left")

    after = t_since_tams_kyr >= 0
    draw_panel(ax2, t_since_tams_kyr, h, burn, conv, after)
    ax2.set_xlim(0, t_since_tams_kyr[-1])
    ax2.set_ylim(0, 1.06 * h["star_mass"][i_tams])
    ax2.set_xlabel("Tempo desde a TAMS (mil anos)")
    ax2.set_ylabel(r"Massa (M$_\odot$)")
    ax2.set_title("Após a TAMS", loc="left")

    for ax in (ax1, ax2):
        style_axis(ax)

    handles = [Line2D([], [], color="black", linewidth=1.8, label="Massa total"),
               Patch(facecolor=BURN_COLOR, edgecolor="none", label="Queima nuclear intensa"),
               Patch(facecolor="none", edgecolor=CONV_COLOR, hatch="///", label="Convecção")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.12, 1.0), ncol=2,
               frameon=False, handlelength=2.2, columnspacing=2.0)
    fig.tight_layout(rect=(0, 0, 1, 0.92), h_pad=1.6)
    output.parent.mkdir(parents=True, exist_ok=True)
    # no creation date in PDF output, so that repeated runs give identical files
    extra = {"metadata": {"CreationDate": None}} if output.suffix.lower() == ".pdf" else {}
    fig.savefig(output, bbox_inches="tight", **extra)
    plt.close(fig)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--history", type=Path, default=DEFAULT_HISTORY, help="MESA history.data file")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="output figure (PDF or PNG)")
    args = parser.parse_args()
    path = make_figure(args.history, args.output)
    print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
