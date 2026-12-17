import re
from pathlib import Path

from stellar_rbef.figure_manifest import ARTICLE_FIGURE_NUMBER, FIGURE_NAME_MAP, REPOSITORY_FIGURES

INCLUDE = re.compile(r"\\includegraphics(?:\[[^]]*\])?\s*\{([^}]+)\}")


def test_manifest_covers_manuscript_figures():
    text = Path("manuscript/main.tex").read_text(encoding="utf-8")
    figures = INCLUDE.findall(text)
    assert set(figures) == set(FIGURE_NAME_MAP)
    assert len(set(FIGURE_NAME_MAP.values())) == len(FIGURE_NAME_MAP)


def test_manifest_follows_article_order():
    text = Path("manuscript/main.tex").read_text(encoding="utf-8")
    assert INCLUDE.findall(text) == list(FIGURE_NAME_MAP)
    assert ARTICLE_FIGURE_NUMBER["diagrama_hr_bokeh.pdf"] == 24
    assert ARTICLE_FIGURE_NUMBER["kippenhahn_padronizado.pdf"] == 30


def test_manuscript_figures_exist():
    for name in FIGURE_NAME_MAP:
        path = Path("manuscript/figures") / name
        assert path.read_bytes().startswith(b"%PDF-"), name


def test_repository_figures_are_mesa_and_kippenhahn():
    assert sorted(ARTICLE_FIGURE_NUMBER[k] for k in REPOSITORY_FIGURES) == list(range(24, 31))
