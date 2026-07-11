from pathlib import Path

from stellar_rbef.figure_manifest import FIGURE_NAME_MAP


def test_generated_pdfs_exist_and_have_pdf_signature():
    root = Path("figures/generated")
    for name in FIGURE_NAME_MAP.values():
        path = root / name
        assert path.stat().st_size > 1000
        assert path.read_bytes().startswith(b"%PDF-")
