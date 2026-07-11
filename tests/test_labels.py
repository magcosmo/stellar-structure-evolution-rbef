import numpy as np
import pytest

from stellar_rbef.utils.labels import format_mass_label, normalize_mass


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (50, "50,0 M⊙"),
        (50.0, "50,0 M⊙"),
        (np.int64(50), "50,0 M⊙"),
        (np.float64(0.5), "0,5 M⊙"),
        ("50", "50,0 M⊙"),
        ("50.0", "50,0 M⊙"),
        ("0,5", "0,5 M⊙"),
        ("0,5 M⊙", "0,5 M⊙"),
        ("1.0 M☉", "1,0 M⊙"),
    ],
)
def test_format_mass_label(value, expected):
    assert format_mass_label(value) == expected


@pytest.mark.parametrize("value", ["", "massive", "M50", None, object(), "nan"])
def test_invalid_mass_label(value):
    with pytest.raises(ValueError, match="Invalid stellar mass value"):
        normalize_mass(value)
