"""Bootstrap repository imports for notebooks in the source-tree layout."""

from __future__ import annotations

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"

if not SRC_DIR.is_dir():
    raise RuntimeError(f"Project source directory not found: {SRC_DIR}")

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

try:
    from stellar_rbef.paths import (  # noqa: E402
        ARTICLE_FIGURES_DIR,
        GENERATED_FIGURES_DIR,
        MESA_DATA_DIR,
        MESA_LOGS_DIR,
        MIST_CONVECTIVE_ZONES_DIR,
        MIST_DATA_DIR,
        MIST_HIGH_MASS_NONROTATING_DIR,
        MIST_HIGH_MASS_ROTATING_DIR,
        MIST_LOW_MASS_NONROTATING_DIR,
        MIST_LOW_MASS_ROTATING_DIR,
        MIST_MASS_LOSS_METALLICITY_DIR,
        MIST_METALLICITY_AGE_GRID_DIR,
        MIST_METALLICITY_GRID_DIR,
        MIST_SINGLE_ISOCHRONE_DIR,
        MIST_TEMPORAL_EVOLUTION_DIR,
        MIST_VERY_MASSIVE_DIR,
        PROJECT_ROOT,
    )
except ImportError as error:
    raise RuntimeError(
        "Could not import stellar_rbef from the repository src layout. "
        f"Expected source directory: {SRC_DIR}"
    ) from error


def require_path(path: Path, description: str) -> Path:
    """Raise a clear error for external data that are not available."""
    if not path.exists():
        raise FileNotFoundError(
            f"Required {description} not found: {path}. "
            "Complete MIST data and MESA profiles are not distributed with this repository."
        )
    return path
