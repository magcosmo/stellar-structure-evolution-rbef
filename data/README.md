# External stellar-model data

Complete MIST tracks and isochrones are not distributed in this Git repository. Obtain the required products from the official [MIST project website](https://mist.science/) and organize them outside the repository. The repository does not download data automatically.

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

The analyses use MIST tracks for 0.3, 0.5, 0.8, 1, 3, 5, 8, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100, and 150 solar masses as applicable to each section. Non-rotating analyses use `v/vcrit = 0`; rotation comparisons use the rotating grid encoded in the source inputs. Isochrone analyses use the single-age collection and metallicity collections at `[Fe/H] = -2, -1, 0, +0.5` as encoded in the notebook.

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

Mass-loss configuration subdirectories belong below `tracks/mass_loss_metallicity/`, following the names documented by the notebook workflow.

For MESA, consult the official [MESA project website](https://mesastar.org/) and [MESA documentation](https://docs.mesastar.org/). The repository includes selected inlists and `mesa/50Msun_Z002/LOGS/history.data`. It does not include `profiles.index`, the 34 `profile*.data` files, the MESA installation, or compiled software. The Kippenhahn notebook requires an external `LOGS` directory containing all of those inputs.

```bash
export STELLAR_RBEF_MIST_DATA="/path/to/organized/mist-data"
export STELLAR_RBEF_MESA_DATA="/path/to/MESA/LOGS"
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
jupyter lab
```

Run Jupyter from the same shell in which the variables were exported. A missing-data error names the expected path. It means that the external layout is incomplete; it does not mean the files should be copied into Git.
