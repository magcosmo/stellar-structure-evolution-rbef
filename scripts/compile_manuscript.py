#!/usr/bin/env python3
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
raise SystemExit(subprocess.run(["bash", str(ROOT / "tools" / "build_manuscript.sh")], cwd=ROOT).returncode)
