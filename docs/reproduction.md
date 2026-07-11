# Reproduction

Install the project, configure `STELLAR_RBEF_MIST_DATA` and `STELLAR_RBEF_MESA_DATA`, and execute the main notebook followed by the Kippenhahn notebook. `scripts/reproduce_all_figures.py` automates standard Jupyter execution. Missing data cause explicit failure; nothing is downloaded or synthesized.

First run `python scripts/check_external_data.py`. The MIST variable points to the organized root described in `data/README.md`; the MESA variable points directly to the external `LOGS` directory. Start Jupyter in the same configured shell. Missing-file messages are deliberate and must be resolved by organizing external inputs, not by committing model datasets.

Final local validation executed the code cells sequentially in fresh Python processes because the managed sandbox prohibited the local sockets required by a Jupyter kernel. The main workflow completed in 541.441 seconds; Kippenhahn completed in 2.627 seconds and read all 34 profiles. Standard Jupyter-kernel execution remains an external-environment check.

All 30 PDFs were nonempty and rasterizable. Twenty-five were pixel-identical to manuscript references at 100 dpi. Five differed: central temperature, central density, mass-loss configuration comparison, 4-Gyr metallicity isochrones, and Kippenhahn.
