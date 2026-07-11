from pathlib import Path


def validate_mesa_logs(path: Path, require_profiles: bool = False) -> Path:
    path = Path(path)
    missing = [name for name in ("history.data",) if not (path / name).is_file()]
    if require_profiles:
        if not (path / "profiles.index").is_file():
            missing.append("profiles.index")
        if not list(path.glob("profile*.data")):
            missing.append("profile*.data")
    if missing:
        raise FileNotFoundError(
            f"Missing MESA inputs in {path}: {', '.join(missing)}. Set STELLAR_RBEF_MESA_DATA to the LOGS directory; profiles are intentionally not included."
        )
    return path
