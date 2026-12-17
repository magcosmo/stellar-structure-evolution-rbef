# Figure manifest

Correspondence between the article figures, the files in `manuscript/figures/`, the regenerated files in `figures/generated/`, and their inputs. The order is that of the article. "Notebook" is `notebooks/stellar_structure_evolution_analysis.ipynb`; its MIST figures (1–23) need the external MIST data described in `data/README.md`. Figures 24–30 need only files distributed in this repository.

In this version, all figures have major and minor ticks on the four sides of each panel. For Figures 1–23 these ticks were added to the PDF files without re-running the MIST analysis; the notebook code now draws the same style. Figures 13, 14, and 17 carry corrected labels ("Fora do núcleo"; [Fe/H] in the panel labels).

| Fig. | Manuscript file | Generated file | Produced by | Inputs |
|---|---|---|---|---|
| 1 | `diagrama_hr_baixa_massa_padronizado.pdf` | `hr_diagram_low_mass_nonrotating.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 0.3, 0.5, 0.8, 1, 3, 5 M☉ |
| 2 | `diagrama_hr_alta_massa_padronizado.pdf` | `hr_diagram_high_mass_nonrotating.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 8, 10, 15, 20, 25, 30, 40 M☉ |
| 3 | `diagrama_hr_baixa_massa_rotacao.pdf` | `hr_diagram_low_mass_rotating.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0.4 grid (no rotation for M ≤ 1.2 M☉); 0.3–5 M☉ |
| 4 | `diagrama_hr_alta_massa_rotacao.pdf` | `hr_diagram_high_mass_rotating.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0.4; 8–40 M☉ |
| 5 | `evolucao_raio_estelar_com_corte.pdf` | `stellar_radius_evolution.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 0.5, 1, 5, 10, 15, 25 M☉; age > 1 Myr |
| 6 | `evolucao_raio_estelar_muito_massivas.pdf` | `very_massive_star_radius_evolution.pdf` | notebook | MIST v1.2 tracks of 40, 60, 80, 100, 150 M☉; age > 1 Myr |
| 7 | `temperatura_efetiva.pdf` | `effective_temperature_evolution.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 0.5–25 M☉; age > 1 Myr |
| 8 | `analise_cadeia_pp.pdf` | `proton_proton_energy_generation.pdf` | notebook | as Figure 7 |
| 9 | `analise_ciclo_cno.pdf` | `cno_cycle_energy_generation.pdf` | notebook | as Figure 7 |
| 10 | `analise_triple_alpha.pdf` | `triple_alpha_energy_generation.pdf` | notebook | as Figure 7 |
| 11 | `evolucao_temperatura_central_processos.pdf` | `central_temperature_evolution.pdf` | notebook | as Figure 7 |
| 12 | `evolucao_densidade_central.pdf` | `central_density_evolution.pdf` | notebook | as Figure 7 |
| 13 | `zonas_convectivas_baixa_media_massa.pdf` | `convective_regions_low_intermediate_mass.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 0.5, 1, 5, 10 M☉; full age range |
| 14 | `zonas_convectivas_estrelas_massivas.pdf` | `convective_regions_high_mass.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 20, 30, 40, 50 M☉; full age range |
| 15 | `evolucao_taxa_perda_massa_corrigido.pdf` | `stellar_mass_loss_rate.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 0.5–25 M☉; age > 1 Myr |
| 16 | `padroes_perda_massa_destaque.pdf` | `highlighted_mass_loss_patterns.pdf` | notebook | MIST v1.2 tracks, [Fe/H] = 0, v/vcrit = 0; 1, 5, 25 M☉; age > 1 Myr |
| 17 | `comparacao_perda_massa_por_configuracao.pdf` | `mass_loss_rotation_metallicity_comparison.pdf` | notebook | MIST v1.2 tracks, v/vcrit = 0.4, [Fe/H] = 0.00, +0.02, +0.20; 1, 5, 25 M☉ (no rotation at 1 M☉) |
| 18 | `isocronas_mist_bokeh.pdf` | `mist_isochrones_selected_ages.pdf` | notebook | MIST v1.2 isochrones, [Fe/H] = 0; 0.1, 1, 10 Gyr |
| 19 | `isocronas_metalicidade_4gyr.pdf` | `mist_isochrones_metallicity_4gyr.pdf` | notebook | MIST v1.2 isochrones, 4 Gyr; [Fe/H] = −2, −1, 0, +0.5 |
| 20 | `isocronas_-2_0.pdf` | `mist_isochrones_feh_minus_2.pdf` | notebook | MIST v1.2 isochrones, [Fe/H] = −2; 1, 4, 7.1, 10 Gyr |
| 21 | `isocronas_-1_0.pdf` | `mist_isochrones_feh_minus_1.pdf` | notebook | as Figure 20, [Fe/H] = −1 |
| 22 | `isocronas_0_0.pdf` | `mist_isochrones_feh_0.pdf` | notebook | as Figure 20, [Fe/H] = 0 |
| 23 | `isocronas_p0_5.pdf` | `mist_isochrones_feh_plus_0_5.pdf` | notebook | as Figure 20, [Fe/H] = +0.5 |
| 24 | `diagrama_hr_bokeh.pdf` | `mesa_hr_diagram_50msun.pdf` | `scripts/mesa_figures.py` or notebook | MESA `history.data` (included) |
| 25 | `evolucao_luminosidade_bokeh.pdf` | `mesa_luminosity_evolution_50msun.pdf` | `scripts/mesa_figures.py` or notebook | MESA `history.data` (included) |
| 26 | `evolucao_temperatura_bokeh.pdf` | `mesa_temperature_evolution_50msun.pdf` | `scripts/mesa_figures.py` or notebook | MESA `history.data` (included) |
| 27 | `evolucao_raio_bokeh.pdf` | `mesa_radius_evolution_50msun.pdf` | `scripts/mesa_figures.py` or notebook | MESA `history.data` (included) |
| 28 | `evolucao_massa_bokeh.pdf` | `mesa_mass_evolution_50msun.pdf` | `scripts/mesa_figures.py` or notebook | MESA `history.data` (included) |
| 29 | `timeline_evolutiva_bokeh.pdf` | `mesa_evolution_timeline_50msun.pdf` | `scripts/mesa_figures.py` or notebook | MESA `history.data` (included) |
| 30 | `kippenhahn_padronizado.pdf` | `kippenhahn_diagram.pdf` | `scripts/kippenhahn_history.py` | MESA `history.data` (included); no profile files |

Isochrones were checked to have v/vcrit = 0 in the [Fe/H] = 0 and −2 files. The mapping is also available programmatically in `src/stellar_rbef/figure_manifest.py`.
