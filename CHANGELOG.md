# Changelog

## 0.2.0 — third revision of the manuscript

- Updated `manuscript/` to the third revised version of the manuscript and its 30 figures.
- Figure 30 (Kippenhahn diagram) is now built from `history.data` only by `scripts/kippenhahn_history.py`; the profile-based notebook and `src/stellar_rbef/kippenhahn/` were removed.
- Added `scripts/mesa_figures.py`, which regenerates Figures 24–29 from `history.data` without the MIST data; `scripts/reproduce_all_figures.py` now always regenerates Figures 24–30 and runs the notebook only when the MIST data are configured.
- Plotting layer: no empty legend box, major and minor ticks on the four sides of each panel, decimal comma on the right axis of the timeline, colormap call compatible with current Matplotlib.
- Notebook: region outside the convective core labelled "Fora do núcleo" (Figures 13–14); [Fe/H] values in the panel labels of Figure 17.
- `figures/generated/` keeps only the outputs that the repository can regenerate by itself (Figures 24–30).
- The figure scripts fix the Matplotlib settings that affect the drawing (DejaVu Sans font, hinting, resolution), so the output does not depend on the local Matplotlib configuration; Figures 24–29 were regenerated with these settings (same data).
- MIST links point to the MIST v1.2 page.
- Documentation aligned with the article: MESA run (main sequence plus ≈ 4.7 kyr; stopped manually; ≈ 6 h), software versions, data layout, figure manifest.

## 0.1.0 — preparation

- Organized the manuscript snapshot, public notebooks, package modules, generated figures, validation tools, tests, citation metadata, and licensing notices.
- Separated the Kippenhahn workflow and added environment-based external-data configuration.
