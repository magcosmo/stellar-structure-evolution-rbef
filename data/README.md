# External stellar-model data

Complete MIST tracks and isochrones are not distributed in this Git repository. Obtain the required products from the official [MIST v1.2 website](https://waps.cfa.harvard.edu/MIST/) and organize them outside the repository. The repository does not download data automatically.

`STELLAR_RBEF_MIST_DATA` must point to a root with this layout:

```text
tracks/
├── low_mass_no_rotation/
├── high_mass_no_rotation/
├── low_mass_rotation/
├── high_mass_rotation/
├── temporal_evolution/
├── mass_loss_metallicity/
├── very_massive/
└── convective_zones/
isochrones/
├── single/
├── metallicity_grid/
└── metallicity_age_grid/
```

The analyses use MIST v1.2 tracks for 0.3, 0.5, 0.8, 1, 3, 5, 8, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100, and 150 solar masses as applicable to each section (see `docs/figure_manifest.md`). Non-rotating analyses use `[Fe/H] = 0` and `v/vcrit = 0`; rotation comparisons use the `v/vcrit = 0.4` grid, in which rotation is absent for M ≤ 1.2 M☉. Isochrone analyses use the single-age collection (`[Fe/H] = 0`; 0.1, 1, and 10 Gyr) and the metallicity collections at `[Fe/H] = -2, -1, 0, +0.5` (4 Gyr; and 1, 4, 7.1, and 10 Gyr).

Historical folder mapping:

| Historical folder | Organized directory |
|---|---|
| `1.a` | `tracks/low_mass_no_rotation/` |
| `1.b` | `tracks/high_mass_no_rotation/` |
| `1.a2` | `tracks/low_mass_rotation/` |
| `1.b2` | `tracks/high_mass_rotation/` |
| `2` | `tracks/temporal_evolution/` |
| `2-MuitoMassivas` | `tracks/very_massive/` |
| `7` | `tracks/convective_zones/` |
| `3` | `isochrones/single/` |
| `4` | `isochrones/metallicity_grid/` |
| `5` | `isochrones/metallicity_age_grid/` |

The mass-loss comparison (Figure 17) uses three subdirectories below `tracks/mass_loss_metallicity/`, all with `v/vcrit = 0.4` and the 1, 5, and 25 M☉ tracks:

| Subdirectory | [Fe/H] |
|---|---|
| `rotation/` | 0.00 |
| `rotation_feh_0_02/` | +0.02 |
| `rotation_feh_0_2/` | +0.20 |

For MESA, consult the official [MESA project website](https://mesastar.org/) and [MESA documentation](https://docs.mesastar.org/). The repository includes the inlists and `mesa/50Msun_Z002/LOGS/history.data` of the 50-solar-mass calculation, which is all that Figures 24–30 (including the Kippenhahn diagram) need. MESA profile files, the MESA installation, and compiled software are not included.

```bash
export STELLAR_RBEF_MIST_DATA="/path/to/organized/mist-data"
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
jupyter lab
```

`STELLAR_RBEF_MESA_DATA` is optional (default: `mesa/50Msun_Z002/LOGS`). Run Jupyter from the same shell in which the variables were exported. A missing-data error names the expected path. It means that the external layout is incomplete; it does not mean the files should be copied into Git.
