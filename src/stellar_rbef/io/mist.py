from pathlib import Path


def validate_mist_root(path: Path) -> Path:
    path = Path(path)
    if not path.is_dir():
        raise FileNotFoundError(
            f"MIST data directory not found: {path}. Set STELLAR_RBEF_MIST_DATA; complete MIST data are not distributed."
        )
    return path
