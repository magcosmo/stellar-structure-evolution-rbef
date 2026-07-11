#!/usr/bin/env python3
"""Execute the two public notebooks in deterministic order."""

import os
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    if not os.environ.get("STELLAR_RBEF_MIST_DATA") or not os.environ.get("STELLAR_RBEF_MESA_DATA"):
        print("Set STELLAR_RBEF_MIST_DATA and STELLAR_RBEF_MESA_DATA before reproduction.", file=sys.stderr)
        return 2
    for notebook in ("stellar_structure_evolution_analysis.ipynb", "kippenhahn_diagram.ipynb"):
        print(f"Executing {notebook}", flush=True)
        command = [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", notebook, "--output", f"../local_validation/{notebook}", "--ExecutePreprocessor.timeout=1800"]
        result = subprocess.run(command, cwd=ROOT / "notebooks", check=False)
        if result.returncode:
            return result.returncode
    generated = {}
    for path in sorted((ROOT / "figures" / "generated").glob("*.pdf")):
        generated[path.name] = {
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
    manifest = ROOT / "figures" / "generated" / "generated_manifest.json"
    manifest.write_text(json.dumps(generated, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
