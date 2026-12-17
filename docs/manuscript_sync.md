# Manuscript snapshot

`manuscript/` holds the LaTeX source of the third revised version of the manuscript (`main.tex`, with the changes of this revision highlighted), the class file (`supporting_files/aa.cls`), and the 30 figures under their article file names (`manuscript/figures/`). The Overleaf project remains the editorial source; this directory is a copy of the resubmitted version and must not receive independent scientific or editorial changes.

Build it with:

```bash
python scripts/compile_manuscript.py
```

which runs `tools/build_manuscript.sh` (two pdfLaTeX passes; output under the ignored `local_validation/latex_build/`). The current snapshot compiles without errors (32 pages).

`tools/compare_overleaf_snapshot.py` compares an exported Overleaf ZIP with `manuscript/` by file hashes. Exit code 0 means equivalence, 1 means content or file-set differences, and 2 means invalid input.
