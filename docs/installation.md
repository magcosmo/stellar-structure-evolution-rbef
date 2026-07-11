# Installation

Use Python 3.10 or newer and install with `python -m pip install -e ".[notebooks,test]"`, or create the Conda environment with `conda env create -f environment.yml`. No system package is installed automatically. LaTeX compilation additionally requires a suitable local TeX distribution.

Configure and check external inputs before starting Jupyter:

```bash
export STELLAR_RBEF_MIST_DATA="/path/to/organized/mist-data"
export STELLAR_RBEF_MESA_DATA="/path/to/MESA/LOGS"
export PYTHONPATH="$PWD/src:${PYTHONPATH:-}"
python scripts/check_external_data.py
jupyter lab
```
