import pytest
from pydantic import ValidationError
from app.domain.nutrition.value_objects.macro_distribution import MacroDistribution


def test_valid_distribution():
    try:
        MacroDistribution(protein_pct=30, carbs_pct=50, fat_pct=20)
    except ValidationError:
        pytest.fail("ValidationError was raised unexpectedly")

def test_invalid_percentage_low():
    with pytest.raises(ValidationError):
        MacroDistribution(protein_pct=-1, carbs_pct=50, fat_pct=51)


def test_invalid_percentage_high():
    with pytest.raises(ValidationError):
        MacroDistribution(protein_pct=101, carbs_pct=0, fat_pct=-1)


def test_invalid_total():
    with pytest.raises(ValidationError):
        MacroDistribution(protein_pct=40, carbs_pct=40, fat_pct=10)


