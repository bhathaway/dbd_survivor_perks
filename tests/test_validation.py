"""Tests for pydantic validation on the Perk model."""

import pytest
from pydantic import ValidationError

from dbd.models import Perk


def test_invalid_activation_rejected():
    with pytest.raises(ValidationError, match="activation"):
        Perk(name="Test", character="Test", activation="pasive")


def test_valid_activation_accepted():
    p = Perk(name="Test", character="Test", activation="triggered")
    assert p.activation == "triggered"
    assert p.activation.value == "triggered"


def test_invalid_interaction_rejected():
    with pytest.raises(ValidationError, match="interactions"):
        Perk(name="Test", character="Test", interactions={"lockr"})


def test_valid_interaction_accepted():
    p = Perk(name="Test", character="Test", interactions={"locker", "chest"})
    assert len(p.interactions) == 2


def test_invalid_precondition_rejected():
    with pytest.raises(ValidationError, match="preconditions"):
        Perk(name="Test", character="Test", preconditions={"injurd"})


def test_valid_precondition_accepted():
    p = Perk(name="Test", character="Test", preconditions={"injured", "not-exhausted"})
    assert len(p.preconditions) == 2


def test_invalid_effect_rejected():
    with pytest.raises(ValidationError, match="effects"):
        Perk(name="Test", character="Test", effects={"hast"})


def test_valid_effect_accepted():
    p = Perk(name="Test", character="Test", effects={"haste", "exhausted"})
    assert len(p.effects) == 2


def test_derived_categories_uses_enum_values():
    """Category values returned by derive_categories are Category enum members."""
    from dbd.categories import derive_categories
    from dbd.enums import Category

    p = Perk(name="Test", character="Test", effects={"haste", "exhausted"})
    cov = derive_categories(p)
    assert cov  # non-empty
    for val in cov:
        assert isinstance(val, Category), f"Expected Category enum, got {type(val)}: {val}"
