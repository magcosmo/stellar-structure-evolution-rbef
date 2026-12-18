# Reproduction

## Figures 24–30 (repository files only)

```bash
python scripts/mesa_figures.py         # Figures 24-29: HR diagram, L, Teff, R, M, timeline
python scripts/kippenhahn_history.py   # Figure 30: Kippenhahn diagram
```

Both read `mesa/50Msun_Z002/LOGS/history.data` (or the `LOGS` directory given by `STELLAR_RBEF_MESA_DATA`). `scripts/mesa_figures.py` runs the figure functions of the MESA section of the main notebook; `scripts/kippenhahn_history.py` builds the Kippenhahn diagram from the convective-zone (`conv_mx1`, `conv_mx2`) and burning-region (`epsnuc_M_*`, threshold `burn_min2`) columns. No MESA profile file is used.

## Figures 1–23 (MIST data required)

Organize the MIST tracks and isochrones as described in `data/README.md`, then:

```bash
export STELLAR_RBEF_MIST_DATA=/path/to/organized/mist-data
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
python scripts/reproduce_all_figures.py
```

`scripts/reproduce_all_figures.py` regenerates Figures 24–30, executes the main notebook when `STELLAR_RBEF_MIST_DATA` is set, and writes `figures/generated/generated_manifest.json` (sizes and SHA-256 of the outputs). The notebook can also be run interactively in Jupyter started from the same shell. Missing data cause explicit failures; nothing is downloaded or synthesized.

## Checks

```bash
python -m pytest
python scripts/validate_repository.py
python scripts/compile_manuscript.py   # requires a TeX distribution
```

The scripts regenerate Figures 24–30 as in `manuscript/figures/`. They fix the Matplotlib settings that affect the drawing (font, hinting and resolution), so the result does not depend on the local Matplotlib configuration. The manuscript compiles without errors (32 pages).
