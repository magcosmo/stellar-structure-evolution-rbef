#!/usr/bin/env python3
"""Read-only validation of external MIST and MESA inputs."""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MIST_DIRS = (
    "tracks/low_mass_no_rotation",
    "tracks/high_mass_no_rotation",
    "tracks/low_mass_rotation",
    "tracks/high_mass_rotation",
    "tracks/temporal_evolution",
    "tracks/mass_loss_metallicity",
    "tracks/very_massive",
    "tracks/convective_zones",
    "isochrones/single",
    "isochrones/metallicity_grid",
    "isochrones/metallicity_age_grid",
)


def find_suffix(root: Path, suffix: str) -> list[Path]:
    """Find inputs read-only, including organized directories implemented as symlinks."""
    found: list[Path] = []
    for directory, _, files in os.walk(root, followlinks=True):
        found.extend(Path(directory) / name for name in files if name.endswith(suffix))
    return found


def main() -> int:
    errors: list[str] = []
    mist_value = os.environ.get("STELLAR_RBEF_MIST_DATA")
    mesa_value = os.environ.get("STELLAR_RBEF_MESA_DATA")

    if not mist_value:
        errors.append("STELLAR_RBEF_MIST_DATA is not set.")
    else:
        mist = Path(mist_value).expanduser()
        if not mist.is_dir():
            errors.append(f"MIST root does not exist: {mist}")
        else:
            for relative in MIST_DIRS:
                directory = mist / relative
                if not directory.is_dir():
                    errors.append(f"Missing MIST directory: {directory}")
            if not find_suffix(mist, ".track.eep"):
                errors.append(f"No .track.eep inputs found below: {mist}")
            if not find_suffix(mist, ".iso"):
                errors.append(f"No .iso inputs found below: {mist}")

    # MESA: the repository includes the history.data of the 50 Msun run; the variable is optional.
    logs = Path(mesa_value).expanduser() if mesa_value else ROOT / "mesa" / "50Msun_Z002" / "LOGS"
    if not (logs / "history.data").is_file():
        errors.append(f"Missing MESA input: {logs / 'history.data'}")

    if errors:
        print("External-data validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        print(
            "Configure the environment variables as documented. Complete MIST data are intentionally not stored in Git; an empty repository data directory is not an instruction to commit them.",
            file=sys.stderr,
        )
        return 1

    print("External-data structure validated without modifying or downloading data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
