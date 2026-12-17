"""Canonical mapping from manuscript figure names to generated public names.

The mapping is ordered as the figures appear in the article (Figures 1-30).
"""

FIGURE_NAME_MAP = {
    "diagrama_hr_baixa_massa_padronizado.pdf": "hr_diagram_low_mass_nonrotating.pdf",
    "diagrama_hr_alta_massa_padronizado.pdf": "hr_diagram_high_mass_nonrotating.pdf",
    "diagrama_hr_baixa_massa_rotacao.pdf": "hr_diagram_low_mass_rotating.pdf",
    "diagrama_hr_alta_massa_rotacao.pdf": "hr_diagram_high_mass_rotating.pdf",
    "evolucao_raio_estelar_com_corte.pdf": "stellar_radius_evolution.pdf",
    "evolucao_raio_estelar_muito_massivas.pdf": "very_massive_star_radius_evolution.pdf",
    "temperatura_efetiva.pdf": "effective_temperature_evolution.pdf",
    "analise_cadeia_pp.pdf": "proton_proton_energy_generation.pdf",
    "analise_ciclo_cno.pdf": "cno_cycle_energy_generation.pdf",
    "analise_triple_alpha.pdf": "triple_alpha_energy_generation.pdf",
    "evolucao_temperatura_central_processos.pdf": "central_temperature_evolution.pdf",
    "evolucao_densidade_central.pdf": "central_density_evolution.pdf",
    "zonas_convectivas_baixa_media_massa.pdf": "convective_regions_low_intermediate_mass.pdf",
    "zonas_convectivas_estrelas_massivas.pdf": "convective_regions_high_mass.pdf",
    "evolucao_taxa_perda_massa_corrigido.pdf": "stellar_mass_loss_rate.pdf",
    "padroes_perda_massa_destaque.pdf": "highlighted_mass_loss_patterns.pdf",
    "comparacao_perda_massa_por_configuracao.pdf": "mass_loss_rotation_metallicity_comparison.pdf",
    "isocronas_mist_bokeh.pdf": "mist_isochrones_selected_ages.pdf",
    "isocronas_metalicidade_4gyr.pdf": "mist_isochrones_metallicity_4gyr.pdf",
    "isocronas_-2_0.pdf": "mist_isochrones_feh_minus_2.pdf",
    "isocronas_-1_0.pdf": "mist_isochrones_feh_minus_1.pdf",
    "isocronas_0_0.pdf": "mist_isochrones_feh_0.pdf",
    "isocronas_p0_5.pdf": "mist_isochrones_feh_plus_0_5.pdf",
    "diagrama_hr_bokeh.pdf": "mesa_hr_diagram_50msun.pdf",
    "evolucao_luminosidade_bokeh.pdf": "mesa_luminosity_evolution_50msun.pdf",
    "evolucao_temperatura_bokeh.pdf": "mesa_temperature_evolution_50msun.pdf",
    "evolucao_raio_bokeh.pdf": "mesa_radius_evolution_50msun.pdf",
    "evolucao_massa_bokeh.pdf": "mesa_mass_evolution_50msun.pdf",
    "timeline_evolutiva_bokeh.pdf": "mesa_evolution_timeline_50msun.pdf",
    "kippenhahn_padronizado.pdf": "kippenhahn_diagram.pdf",
}

ARTICLE_FIGURE_NUMBER = {name: number for number, name in enumerate(FIGURE_NAME_MAP, start=1)}

# Figures written by the main notebook (MIST data required for Figures 1-23).
MAIN_NOTEBOOK_FIGURES = {k: v for k, v in FIGURE_NAME_MAP.items() if k != "kippenhahn_padronizado.pdf"}

# Figures 24-29: scripts/mesa_figures.py (or the MESA section of the notebook).
MESA_FIGURES = {k: v for k, v in FIGURE_NAME_MAP.items() if 24 <= ARTICLE_FIGURE_NUMBER[k] <= 29}

# Figure 30: scripts/kippenhahn_history.py, from history.data only.
KIPPENHAHN_FIGURE = {"kippenhahn_padronizado.pdf": "kippenhahn_diagram.pdf"}

# Figures that can be regenerated with the files distributed in this repository.
REPOSITORY_FIGURES = {**MESA_FIGURES, **KIPPENHAHN_FIGURE}
