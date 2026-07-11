import re
from pathlib import Path

from stellar_rbef.figure_manifest import FIGURE_NAME_MAP


def test_manifest_covers_manuscript_figures():
    text = Path("manuscript/main.tex").read_text()
    figures = set(re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", text))
    assert figures == set(FIGURE_NAME_MAP)
    assert len(set(FIGURE_NAME_MAP.values())) == len(FIGURE_NAME_MAP)
