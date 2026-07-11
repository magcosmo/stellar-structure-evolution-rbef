# Publication checklist

| Requirement | Status | Evidence |
|---|---|---|
| Main notebook executes completely in a Jupyter kernel | blocked | All scientific cells passed sequentially in a fresh process, but sandbox policy prevented the kernel's local socket |
| Kippenhahn notebook executes completely in a Jupyter kernel | blocked | All cells passed sequentially and 34 profiles were read; Jupyter kernel socket remained unavailable |
| Highlighted mass-loss figure executes | passed | Valid PDF; legend and percentages match reference text |
| All 30 expected figures generated | passed | Manifest and PDF checks |
| All generated PDFs valid | passed | `pdfinfo`/rasterization validation |
| No stored notebook exception | passed | Automated notebook test |
| No personal path in public files | passed | Privacy scan after cleanup |
| No complete MIST data or MESA profiles tracked | passed | File audit |
| Unit tests pass | passed | 30 tests passed in the final run |
| Package imports | passed | Editable wheel built locally and imported through its `.pth` installation |
| Citation and environment syntax | passed | YAML and TOML parsing passed |
| Manuscript matches Overleaf | passed | 34 mapped files equal; zero different |
| Manuscript compiles | failed | Canonical line 251 produces `Missing number, treated as zero` |
| Figure manifest complete | passed | 30 manuscript entries mapped |
| Regenerated figures match references | blocked | 25 pixel-identical; 5 different |
| Scientific selection questions resolved | blocked | `skip_first=200`, EEP 202, and age-cut interpretation require human review |
| No remote or push | passed | Zero remotes; no push performed |

Current classification: **NOT PUBLICATION-READY — BLOCKERS REMAIN**.
