# Stellar Evolution with MIST Tracks and MESA Simulations

Computational companion to the manuscript *Evolução estelar com trilhas MIST e simulações MESA em uma abordagem didática para o ensino de Astrofísica*, submitted to the Revista Brasileira de Ensino de Física (RBEF).

The work has a didactic-computational purpose: it connects stellar structure, evolution, mass loss, and nucleosynthesis with reproducible Python analyses of MIST v1.2 tracks and isochrones and of a 50-solar-mass MESA calculation.

## Authors and affiliation

Matheus Augusto Garcia de Morais (Garcia, M. A.), I. V. B. Carvalho, P. L. L. Oliveira, C. V. J. Porto, C. C. S. Santos, M. S. Santos, R. G. Sousa, and D. M. Souto — Departamento de Física, Universidade Federal de Sergipe.

## Status

Version 0.2.0 corresponds to the third revised version of the manuscript. `manuscript/` holds its LaTeX source and the 30 figures, and compiles without errors with `python scripts/compile_manuscript.py`. Figures 24–30 (MESA) can be regenerated with the files in this repository alone; Figures 1–23 (MIST) require the external MIST data described below.

## What is in the repository

| Content | Location | Notes |
|---|---|---|
| Manuscript source and figures | `manuscript/` | Figures keep the file names used in the article |
| Main analysis notebook | `notebooks/stellar_structure_evolution_analysis.ipynb` | Figures 1–29 |
| MESA figures from `history.data` | `scripts/mesa_figures.py` | Figures 24–29, no external data |
| Kippenhahn diagram from `history.data` | `scripts/kippenhahn_history.py` | Figure 30, no external data |
| MESA inlists and `history.data` (50 M☉, Z = 0.02) | `mesa/50Msun_Z002/` | MESA profile files are not used and not distributed |
| Regenerated outputs | `figures/generated/` | Figures 24–30; the MIST figures are written here when the notebook runs |
| Documentation | `docs/`, `data/README.md` | Figure map, data layout, limitations |

The correspondence between article figures, files, and inputs is in [`docs/figure_manifest.md`](docs/figure_manifest.md).

## Data: obtained from MIST or produced by the authors

- **Obtained from the [MIST v1.2 website](https://waps.cfa.harvard.edu/MIST/), not redistributed here:** the MIST v1.2 evolutionary tracks (`.eep`) and isochrones (`.iso`) used in Figures 1–23. [`data/README.md`](data/README.md) lists the grids and explains how to organize them.
- **Produced by the authors, in this repository:** the analysis code, notebook, and scripts; the inlists and `history.data` of the 50-solar-mass MESA run; and the figures.

## Installation

```bash
python -m pip install -e ".[notebooks,test]"
```

Software versions: Figures 1–23 were produced with Python 3.13.5, NumPy 2.1.3, pandas 2.2.3, and Matplotlib 3.10.1 (Figures 13, 14, and 17 were later redrawn with corrected labels). For this version, minor ticks and ticks on the four sides of each panel were added to their PDF files without re-running the MIST analysis; the notebook code now draws the same tick style. Figures 24–30 were regenerated for this version with Python 3.13 and Matplotlib 3.11.2. The figures are drawn with Matplotlib through a Bokeh-compatible layer (`src/stellar_rbef/plotting/rbef_compat.py`), so they do not depend on the installed Bokeh version. The code runs with Matplotlib 3.8 or newer; dependency ranges in `pyproject.toml` are not exact reproducibility pins.

## Reproduction

Figures 24–30, with the files in this repository only:

```bash
python scripts/mesa_figures.py         # Figures 24-29
python scripts/kippenhahn_history.py   # Figure 30
```

All figures, after organizing the MIST data as described in [`data/README.md`](data/README.md):

```bash
export STELLAR_RBEF_MIST_DATA=/path/to/organized/mist-data
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
python scripts/reproduce_all_figures.py
```

or open the notebook in Jupyter from the same shell. `STELLAR_RBEF_MESA_DATA` is optional; by default the code reads `mesa/50Msun_Z002/LOGS/history.data`. Outputs are written to `figures/generated/` with descriptive English names.

## The 50-solar-mass MESA calculation

- MESA r23.05.1, initial mass 50 M☉, Z = 0.02, wind scaling factors 2.0 (non-default); inlists in `mesa/50Msun_Z002/inlists/`.
- The calculation starts from the ZAMS, to which an age t₀ = 1 Myr is assigned; the integrated time is Δt = t − t₀.
- It covers the whole main sequence (central hydrogen X_c < 10⁻⁴ at Δt ≈ 4.231 Myr) and the following ≈ 4.7 thousand years, at the beginning of the crossing of the HR diagram. The mass decreases from 50 to 26.42 M☉, almost all of it during the main sequence.
- The run has 1660 models; `history.data` stores 333 of them. It was stopped manually after model 1660, when the time step had fallen to about one year; up to that point it took about 6 hours on a personal computer.

## Scientific limitations

See [`docs/limitations.md`](docs/limitations.md). In short: the MESA run does not reach helium burning; low-mass MIST tracks keep pre-ZAMS points in the time plots; the MIST grid includes no rotation for M ≤ 1.2 M☉; and `history.data` records only the two largest convective zones of each model.

## Citation and license

Citation metadata are provided in `CITATION.cff`. Original repository software is MIT-licensed; exclusions are listed in `LICENSE-NOTICE.md`.

## Acknowledgements and contact

This project uses MIST and MESA resources under their respective terms. For reproducibility questions, open an issue; do not include private datasets or referee correspondence.
