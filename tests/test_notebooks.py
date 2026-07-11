import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_public_notebooks_are_structurally_clean():
    for path in (ROOT / "notebooks").glob("*.ipynb"):
        nb = json.loads(path.read_text())
        assert all("".join(c.get("source", [])).strip() for c in nb["cells"])
        assert not any(o.get("output_type") == "error" for c in nb["cells"] for o in c.get("outputs", []))
        private_patterns = ("/" + "home/", "Desk" + "top/", "Down" + "loads/")
        assert not any(pattern in path.read_text() for pattern in private_patterns)
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                ast.parse("".join(cell["source"]))
