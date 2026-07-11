# Scientific and computational limitations

- The work is primarily a didactic-computational treatment of stellar structure, evolution, and nucleosynthesis.
- The selected 50-solar-mass MESA output covers approximately 5.2 million years and remains essentially on the main sequence. It must not be described as reaching later evolutionary phases that are absent from the output.
- Low-mass MIST tracks may retain pre-ZAMS points. Their inclusion or exclusion must be handled explicitly.
- Non-rotating MIST analyses use `v/vcrit = 0`.
- Hertzsprung--Russell diagrams require the temperature axis to decrease from left to right.
- Physical units, masses, ages, metallicities, rotation rates, labels, and legends must remain consistent with the manuscript.
- The canonical notebooks contain both age-based filtering and generic `skip_first` row-skipping interfaces. These choices require human scientific review before refactoring.
- Complete MIST inputs are unavailable inside the repository, so the current tree alone cannot reproduce the MIST figures.
- Some Kippenhahn cells require `profiles.index` and `profile*.data`, which are not included at this stage.
- The exact MESA and MIST release identifiers have not been verified from the selected files and are not stated here.

