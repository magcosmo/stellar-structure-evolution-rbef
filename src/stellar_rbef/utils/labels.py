"""Validated scientific label formatting."""

from __future__ import annotations

import numbers
import re


_FORMATTED_MASS = re.compile(
    r"^\s*([-+]?\d+(?:[.,]\d+)?)\s*(?:M\s*[☉⊙]|M[_ ]?sun|solar masses?)?\s*$",
    re.IGNORECASE,
)


def normalize_mass(value: object) -> float:
    """Return a finite numeric mass without silently accepting arbitrary text."""
    if isinstance(value, numbers.Real):
        number = float(value)
    elif isinstance(value, str):
        match = _FORMATTED_MASS.fullmatch(value)
        if not match:
            raise ValueError(f"Invalid stellar mass value: {value!r}")
        number = float(match.group(1).replace(",", "."))
    else:
        raise ValueError(f"Invalid stellar mass value: {value!r}")

    if not (-float("inf") < number < float("inf")):
        raise ValueError(f"Invalid stellar mass value: {value!r}")
    return number


def format_mass_label(value: object) -> str:
    """Format a validated mass with one decimal and a decimal comma."""
    return f"{normalize_mass(value):.1f}".replace(".", ",") + " M⊙"
