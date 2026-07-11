#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []
for path in ROOT.rglob("*"):
    if not path.is_file() or path.name == "LOCAL_NOTES.md" or ".git" in path.parts or "local_validation" in path.parts:
        continue
    if path.suffix in {".md", ".py", ".toml", ".yml", ".yaml", ".ipynb", ".tex"}:
        text = path.read_text(errors="replace")
        private_patterns = ("/" + "home/", "Desk" + "top/", "Down" + "loads/")
        if any(pattern in text for pattern in private_patterns):
            errors.append(f"personal path: {path}")
for path in (ROOT / "notebooks").glob("*.ipynb"):
    nb = json.loads(path.read_text())
    if any(not "".join(c.get("source", [])).strip() for c in nb["cells"]):
        errors.append(f"empty cell: {path}")
    if any(o.get("output_type") == "error" for c in nb["cells"] for o in c.get("outputs", [])):
        errors.append(f"stored error: {path}")
print("\n".join(errors) if errors else "Repository structural validation passed.")
raise SystemExit(bool(errors))
