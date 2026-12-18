# Data sources

Complete MIST v1.2 track and isochrone files are external and not versioned. Obtain them from the official [MIST v1.2 website](https://waps.cfa.harvard.edu/MIST/) and set `STELLAR_RBEF_MIST_DATA` to a directory following `data/README.md`. Release metadata, licensing terms, and redistribution conditions remain governed by the provider.

The repository includes the inlists and the `history.data` of the 50-solar-mass MESA r23.05.1 calculation (`mesa/50Msun_Z002/`). All MESA figures, including the Kippenhahn diagram, are built from `history.data`; MESA profile files are neither used nor distributed. The MESA installation and SDK are not included; see the official [MESA website](https://mesastar.org/) and [documentation](https://docs.mesastar.org/).
