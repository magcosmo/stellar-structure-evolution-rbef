#!/usr/bin/env python3
"""Figures 24-29 of the manuscript from the 50 Msun MESA ``history.data`` alone.

The six figures (HR diagram, luminosity, effective temperature, radius, mass and
the luminosity/temperature timeline) are drawn by the functions of the MESA
section of ``notebooks/stellar_structure_evolution_analysis.ipynb``. This script
runs those same functions, without executing the MIST part of the notebook, so
the figures can be regenerated with the files distributed in the repository.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from stellar_rbef.plotting import rbef_compat  # noqa: E402

NOTEBOOK = ROOT / "notebooks" / "stellar_structure_evolution_analysis.ipynb"
DEFAULT_LOGS = ROOT / "mesa" / "50Msun_Z002" / "LOGS"
DEFAULT_OUTPUT = ROOT / "figures" / "generated"
START_MARKER = "    def create_hr_diagram():"
STOP_MARKER = "    # ====== CRIAR E SALVAR TODAS AS FIGURAS ======"
FIGURES = {
    "create_hr_diagram": "mesa_hr_diagram_50msun.pdf",
    "create_luminosity_evolution": "mesa_luminosity_evolution_50msun.pdf",
    "create_temperature_evolution": "mesa_temperature_evolution_50msun.pdf",
    "create_radius_evolution": "mesa_radius_evolution_50msun.pdf",
    "create_mass_evolution": "mesa_mass_evolution_50msun.pdf",
    "create_timeline": "mesa_evolution_timeline_50msun.pdf",
}


def figure_functions(data: np.ndarray) -> dict:
    """Load the figure-building functions from the MESA cell of the notebook."""
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    for cell in notebook["cells"]:
        source = "".join(cell.get("source", []))
        if cell["cell_type"] == "code" and START_MARKER in source and STOP_MARKER in source:
            block = source[source.index(START_MARKER):source.index(STOP_MARKER)]
            break
    else:
        raise RuntimeError(f"MESA figure functions not found in {NOTEBOOK}")
    names = ("figure", "ColumnDataSource", "Label", "Range1d", "HoverTool", "LinearAxis",
             "rbef_apply_comma_ticks", "Div")
    namespace = {name: getattr(rbef_compat, name) for name in names}
    namespace.update(np=np, data=data)
    exec(compile(textwrap.dedent(block), str(NOTEBOOK), "exec"), namespace)
    return namespace


# Fixed Matplotlib settings, so that the figures do not depend on the local
# Matplotlib configuration (default font, hinting, screen resolution).
FIXED_RC = {"font.family": "DejaVu Sans", "font.size": 10.0, "mathtext.fontset": "dejavusans",
            "text.hinting": "no_hinting", "figure.dpi": 200, "pdf.fonttype": 3}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    env_logs = os.environ.get("STELLAR_RBEF_MESA_DATA")
    parser.add_argument("--logs", type=Path, default=Path(env_logs) if env_logs else DEFAULT_LOGS,
                        help="MESA LOGS directory containing history.data")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    history = args.logs / "history.data"
    if not history.is_file():
        raise SystemExit(f"history.data not found: {history}")
    data = np.genfromtxt(history, skip_header=5, names=True)
    namespace = figure_functions(data)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(FIXED_RC)
    for function, filename in FIGURES.items():
        fig, _ = namespace[function]().render()
        # no creation date in the PDF, so that repeated runs give identical files
        fig.savefig(args.output_dir / filename, dpi=300, bbox_inches="tight", metadata={"CreationDate": None})
        plt.close(fig)
        print(f"Wrote {args.output_dir / filename}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
