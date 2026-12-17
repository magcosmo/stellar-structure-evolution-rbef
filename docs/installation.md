# Installation

Use Python 3.10 or newer and install with `python -m pip install -e ".[notebooks,test]"`, or create the Conda environment with `conda env create -f environment.yml`. No system package is installed automatically. LaTeX compilation additionally requires a TeX distribution.

Figures 24–30 need no further configuration. For the MIST figures, configure and check the external data before starting Jupyter:

```bash
export STELLAR_RBEF_MIST_DATA="/path/to/organized/mist-data"
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
jupyter lab
```

`STELLAR_RBEF_MESA_DATA` is optional: by default the code reads `mesa/50Msun_Z002/LOGS/history.data`.
