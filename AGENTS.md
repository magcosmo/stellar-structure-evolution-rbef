# Repository working rules

- Never change physical parameters silently. Explain every scientifically meaningful change.
- Never replace age-based cuts with row-count cuts without an explicit scientific justification.
- Preserve physical units and document conversions.
- Preserve the reversed temperature axis in Hertzsprung--Russell diagrams.
- Keep masses, ages, rotation rates, metallicities, labels, and legends consistent with the article.
- Treat the 50-solar-mass MESA run as covering the whole main sequence (TAMS at Δt ≈ 4.231 Myr after the ZAMS, t₀ = 1 Myr) and about 4.7 thousand years after it; do not claim later phases that the run did not reach.
- Account for possible pre-ZAMS points in low-mass tracks.
- Treat non-rotating MIST analyses as having `v/vcrit = 0`; the MIST rotating grid has no rotation for M ≤ 1.2 M☉.
- Build MESA figures, including the Kippenhahn diagram, from `history.data` only; MESA profiles are not distributed.
- Do not publish complete MIST datasets from this repository.
- Do not publish referee-response material by default.
- Never run `git push` or create remote releases without explicit user authorization.
- Never delete, move, rename, or modify source files outside this repository.
- Prefer English for public repository files and Portuguese for reports addressed directly to the user.

