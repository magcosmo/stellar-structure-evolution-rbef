# Overleaf manuscript synchronization

## Final-phase status

The latest available Overleaf ZIP has SHA-256 `89574814ddec7c411cf81c25d9a0e1500d9d0d1a305ba325c400bc1cb724326b`. Comparison found 34 mapped files equal, zero mapped files different, and 40 additional historical/unused ZIP files. The repository snapshot was not overwritten.

Canonical compilation fails at `main.tex` line 251 with `Missing number, treated as zero`. The same line is present in the Overleaf snapshot, so no divergent repository-only correction was applied. This is an editorial publication blocker.

Comparison date: 2026-07-11 (local project time).

## Authority and snapshot

The Overleaf project is the editorial authority for the RBEF submission. The compared export was `rbef-overleaf-latest.zip`, with SHA-256:

```text
89574814ddec7c411cf81c25d9a0e1500d9d0d1a305ba325c400bc1cb724326b
```

The archive was checked for unsafe paths and extracted only under ignored local validation. It contains three complete TeX candidates: `main.tex`, `main2.tex`, and `main_backup.tex`. `main.tex` was identified as the principal document because it has the conventional root name and the latest archive timestamp. It also contains editorial/scientific changes relative to `main2.tex`; those differences were not reconciled locally because the Overleaf source is authoritative.

## Pre-synchronization comparison

The Phase 2 repository manuscript was derived from the archive's `main2.tex` plus one local TeX grouping correction. Compared with the authoritative Overleaf `main.tex`, it therefore contained both the local syntax correction and editorial/scientific differences.

Among the mapped canonical subset before synchronization:

- 21 files were identical;
- 11 files differed: `main.tex`, `analise_cadeia_pp.pdf`, `analise_ciclo_cno.pdf`, `diagrama_hr_baixa_massa_padronizado.pdf`, `diagrama_hr_bokeh.pdf`, `evolucao_luminosidade_bokeh.pdf`, `evolucao_massa_bokeh.pdf`, `evolucao_raio_bokeh.pdf`, `evolucao_temperatura_bokeh.pdf`, `evolucao_temperatura_central_processos.pdf`, and `isocronas_metalicidade_4gyr.pdf`;
- `aa.bst` and `references.bib` existed only in the Overleaf snapshot's mapped editorial subset;
- `aa.cls` was identical.

Textual diffs for differing TeX/class/style/bibliography files are retained under ignored `local_validation/overleaf_diffs/`. The complete snapshot tree and hashes are also retained locally.

## Synchronized editorial files

The following are now exact copies of the authoritative snapshot:

- `manuscript/main.tex` from Overleaf `main.tex`;
- `manuscript/supporting_files/aa.cls`;
- `manuscript/supporting_files/aa.bst`;
- `manuscript/supporting_files/references.bib`;
- all 30 figures referenced by Overleaf `main.tex` under `manuscript/figures/`.

Post-synchronization comparison reports 34 equal mapped files, zero different mapped files, and zero repository-only files. Forty files remain only in the ZIP; these are alternative/legacy TeX sources, unused PNG/JPG figures, and the class readme. They were not copied because they are not required by the identified principal document and would duplicate historical material.

## Phase 2 local syntax correction

The grouping correction from `{[$\\rm M_\\odot$]}` is **not** present in Overleaf `main.tex`. It was removed from the canonical repository snapshot. The one-line local compilation patch is retained only at:

```text
local_validation/latex_patches/phase2_table_unit_syntax.patch
```

The correction needs to be made in Overleaf if the authoritative document is expected to compile with the validated local pdfTeX toolchain. It must not be silently reapplied only in the repository.

## Future comparison

`tools/compare_overleaf_snapshot.py` performs read-only hash comparison. Exit code 0 means complete equivalence, 1 means content/set differences, and 2 means invalid input or structure. The current full-ZIP comparison returns 1 solely because 40 unused/historical files remain ZIP-only; all 34 synchronized equivalents are identical.
