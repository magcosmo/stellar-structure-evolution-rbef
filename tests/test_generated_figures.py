from pathlib import Path

from stellar_rbef.figure_manifest import REPOSITORY_FIGURES


def test_generated_pdfs_exist_and_have_pdf_signature():
    """Figures 24-30 are regenerated from files distributed in the repository."""
    root = Path("figures/generated")
    for name in REPOSITORY_FIGURES.values():
        path = root / name
        assert path.stat().st_size > 1000
        assert path.read_bytes().startswith(b"%PDF-")
