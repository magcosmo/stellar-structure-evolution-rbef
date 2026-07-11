#!/usr/bin/env python3
"""Compare an Overleaf ZIP snapshot with the organized manuscript tree."""

from __future__ import annotations

import argparse
import hashlib
import sys
import tempfile
import zipfile
from pathlib import Path


ERROR = 2


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_extract(archive: zipfile.ZipFile, destination: Path) -> None:
    root = destination.resolve()
    for member in archive.infolist():
        target = (destination / member.filename).resolve()
        if root != target and root not in target.parents:
            raise ValueError(f"Unsafe archive path: {member.filename}")
    archive.extractall(destination)


def find_snapshot_root(extraction_dir: Path) -> Path:
    children = list(extraction_dir.iterdir())
    if len(children) == 1 and children[0].is_dir():
        return children[0]
    return extraction_dir


def snapshot_files(root: Path) -> dict[str, Path]:
    return {
        path.relative_to(root).as_posix(): path
        for path in root.rglob("*")
        if path.is_file()
    }


def manuscript_files(root: Path) -> dict[str, Path]:
    result: dict[str, Path] = {}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if relative.parts and relative.parts[0] in {"figures", "supporting_files"}:
            key = Path(*relative.parts[1:]).as_posix()
        else:
            key = relative.as_posix()
        if key in result:
            raise ValueError(f"Ambiguous manuscript key: {key}")
        result[key] = path
    return result


def compare(zip_path: Path, manuscript_dir: Path) -> int:
    if not zip_path.is_file() or zip_path.suffix.lower() != ".zip":
        print(f"Error: not a readable ZIP file: {zip_path}", file=sys.stderr)
        return ERROR
    if not manuscript_dir.is_dir():
        print(f"Error: manuscript directory not found: {manuscript_dir}", file=sys.stderr)
        return ERROR

    try:
        with tempfile.TemporaryDirectory(prefix="overleaf-compare-") as temporary:
            extraction_dir = Path(temporary)
            with zipfile.ZipFile(zip_path) as archive:
                safe_extract(archive, extraction_dir)
            snapshot = snapshot_files(find_snapshot_root(extraction_dir))
            manuscript = manuscript_files(manuscript_dir)
            snapshot_keys = set(snapshot)
            manuscript_keys = set(manuscript)
            common = snapshot_keys & manuscript_keys
            equal = sorted(key for key in common if sha256(snapshot[key]) == sha256(manuscript[key]))
            different = sorted(common - set(equal))
            only_zip = sorted(snapshot_keys - manuscript_keys)
            only_manuscript = sorted(manuscript_keys - snapshot_keys)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"Error: {error}", file=sys.stderr)
        return ERROR

    groups = (
        ("Equal files", equal),
        ("Different files", different),
        ("Only in ZIP", only_zip),
        ("Only in manuscript", only_manuscript),
    )
    for title, entries in groups:
        print(f"{title} ({len(entries)}):")
        for entry in entries:
            print(f"  {entry}")

    return 1 if different or only_zip or only_manuscript else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_path", type=Path, help="Path to an Overleaf ZIP export")
    parser.add_argument(
        "--manuscript",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "manuscript",
        help="Organized manuscript directory to compare",
    )
    arguments = parser.parse_args(argv)
    return compare(arguments.zip_path, arguments.manuscript)


if __name__ == "__main__":
    raise SystemExit(main())

