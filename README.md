# Stellar Evolution with MIST Tracks and MESA Simulations

Computational companion to the manuscript *Evolução estelar com trilhas MIST e simulações MESA em uma abordagem didática para o ensino de Astrofísica*, submitted to the Revista Brasileira de Ensino de Física (RBEF).

The work has a didactic-computational purpose: it connects stellar structure, evolution, mass loss, and nucleosynthesis with reproducible Python analyses of MIST tracks/isochrones and a selected 50-solar-mass MESA calculation.

## Authors and affiliation

Matheus Augusto Garcia de Morais (Garcia, M. A.), I. V. B. Carvalho, P. L. L. Oliveira, C. V. J. Porto, C. C. S. Santos, M. S. Santos, R. G. Sousa, and D. M. Souto — Departamento de Física, Universidade Federal de Sergipe.

## Status

The computational notebooks execute with the locally configured external datasets. The repository is **not yet fully publication-ready** because the current canonical Overleaf snapshot fails LaTeX compilation at line 251 and five regenerated figures differ visually from their manuscript references. See [`docs/publication_checklist.md`](docs/publication_checklist.md).

## Installation

```bash
python -m pip install -e ".[notebooks,test]"
```

The validated local environment used Python 3.13.5, NumPy 2.1.3, pandas 2.2.3, Matplotlib 3.10.0, Bokeh 3.6.2, h5py 3.12.1, and nbformat 5.10.4. Dependency ranges are intentionally not exact reproducibility pins.

## External data

Complete MIST data and MESA profiles are not distributed. Configure:

```bash
export STELLAR_RBEF_MIST_DATA=/path/to/public-layout-mist-data
export STELLAR_RBEF_MESA_DATA=/path/to/MESA/LOGS
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
jupyter lab
```

The MIST root must follow the layout in [`data/README.md`](data/README.md). The MESA `LOGS` directory must provide `history.data`; the Kippenhahn workflow additionally requires `profiles.index` and its corresponding profile files.

Run Jupyter from the same shell that received the environment variables. The empty placeholders below `data/mist/` document the required layout; the notebooks do not expect those directories to populate themselves, and missing inputs must never be committed merely to silence an error.

## Reproduction

Open and execute, in order:

- `notebooks/stellar_structure_evolution_analysis.ipynb`
- `notebooks/kippenhahn_diagram.ipynb`

Or run:

```bash
python scripts/reproduce_all_figures.py
```

Generated public figures are written to `figures/generated/`. In the configured local validation, all 30 manuscript figures were generated. Twenty-five were pixel-identical to their references at the tested rasterization, while five documented outputs differed visually. No claim of scientific equivalence is made without human validation. Manuscript reference figures retain their canonical Overleaf names under `manuscript/figures/`; the explicit mapping is in [`docs/figure_manifest.md`](docs/figure_manifest.md).

## Repository structure

- `src/stellar_rbef/`: path configuration, readers, labels, plotting, and Kippenhahn support.
- `notebooks/`: the two public computational workflows.
- `manuscript/`: byte-preserved snapshot of the canonical Overleaf project subset.
- `mesa/`: selected inlists and approved `history.data` only.
- `data/`: external-data layout documentation; no complete MIST files.
- `figures/generated/`: regenerated scientific outputs.
- `docs/`: provenance, limitations, selection criteria, and validation status.
- `tests/`: tests that do not require complete external datasets.

## Scientific limitations

Low-mass tracks may retain pre-ZAMS points. The relation among `skip_first=200`, EEP 202, and physical age-based selections remains a documented scientific question. The 50-solar-mass MESA calculation covers approximately 5.2 Myr and remains essentially on the main sequence; it must not be described as reaching later phases.

## Manuscript policy

The Overleaf project is the editorial source of truth. `manuscript/` is a verifiable snapshot and must not accumulate independent scientific or editorial changes.

## Citation and license

Citation metadata are provided in `CITATION.cff`. Original repository software is MIT-licensed; important exclusions are listed in `LICENSE-NOTICE.md`.

## Acknowledgements and contact

This project uses MIST and MESA resources under their respective terms. For reproducibility questions or proposed scientific changes, open an issue after the repository is published; do not include private datasets or referee correspondence.
