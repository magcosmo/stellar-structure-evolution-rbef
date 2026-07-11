"""Repository-relative paths used by the stellar RBEF project."""

from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MANUSCRIPT_DIR = PROJECT_ROOT / "manuscript"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
DATA_DIR = PROJECT_ROOT / "data"
MIST_DATA_DIR = Path(
    os.environ.get("STELLAR_RBEF_MIST_DATA", DATA_DIR / "mist")
).expanduser()
_mesa_external = os.environ.get("STELLAR_RBEF_MESA_DATA")
MESA_LOGS_DIR = (
    Path(_mesa_external).expanduser()
    if _mesa_external
    else PROJECT_ROOT / "mesa" / "50Msun_Z002" / "LOGS"
)
MESA_DATA_DIR = MESA_LOGS_DIR.parent
MESA_DIR = MESA_DATA_DIR
FIGURES_DIR = PROJECT_ROOT / "figures"
ARTICLE_FIGURES_DIR = FIGURES_DIR / "article"
GENERATED_FIGURES_DIR = FIGURES_DIR / "generated"
DOCS_DIR = PROJECT_ROOT / "docs"

MIST_TRACKS_DIR = MIST_DATA_DIR / "tracks"
MIST_ISOCHRONES_DIR = MIST_DATA_DIR / "isochrones"
MIST_LOW_MASS_NONROTATING_DIR = MIST_TRACKS_DIR / "low_mass_no_rotation"
MIST_HIGH_MASS_NONROTATING_DIR = MIST_TRACKS_DIR / "high_mass_no_rotation"
MIST_LOW_MASS_ROTATING_DIR = MIST_TRACKS_DIR / "low_mass_rotation"
MIST_HIGH_MASS_ROTATING_DIR = MIST_TRACKS_DIR / "high_mass_rotation"
MIST_TEMPORAL_EVOLUTION_DIR = MIST_TRACKS_DIR / "temporal_evolution"
MIST_MASS_LOSS_METALLICITY_DIR = MIST_TRACKS_DIR / "mass_loss_metallicity"
MIST_VERY_MASSIVE_DIR = MIST_TRACKS_DIR / "very_massive"
MIST_CONVECTIVE_ZONES_DIR = MIST_TRACKS_DIR / "convective_zones"
MIST_SINGLE_ISOCHRONE_DIR = MIST_ISOCHRONES_DIR / "single"
MIST_METALLICITY_GRID_DIR = MIST_ISOCHRONES_DIR / "metallicity_grid"
MIST_METALLICITY_AGE_GRID_DIR = MIST_ISOCHRONES_DIR / "metallicity_age_grid"
