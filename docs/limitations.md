# Scientific and computational limitations

- The work is primarily a didactic-computational treatment of stellar structure, evolution, and nucleosynthesis.
- The 50-solar-mass MESA calculation covers the whole main sequence (central hydrogen below 1e-4 at Δt ≈ 4.231 Myr after the ZAMS) and about 4.7 thousand years after it. It was stopped manually when the time step had fallen to about one year, so it does not reach helium burning or later phases. The wind scaling factors (2.0) are not MESA defaults.
- The MESA figures use the age assigned to each model, t, with t₀ = 1 Myr at the ZAMS; the integrated time is Δt = t − t₀.
- `history.data` records only the two largest convective zones of each model, which interrupts the hatched regions of the Kippenhahn diagram near the end of the run; overshooting regions are not drawn there.
- Low-mass MIST tracks keep pre-ZAMS points in the time plots, which exclude only ages below 1 Myr (Figures 13 and 14 show the full age range).
- The MIST grid includes no rotation for M ≤ 1.2 M☉ and increases it gradually up to v/vcrit = 0.4 at 1.8 M☉ (Choi et al. 2016); rotation effects are discussed only for 3–40 M☉.
- Complete MIST inputs are not distributed, so Figures 1–23 cannot be regenerated from the repository alone.
- Hertzsprung–Russell diagrams keep the temperature axis decreasing from left to right.
