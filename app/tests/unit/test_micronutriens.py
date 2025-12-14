import pytest
from pydantic import ValidationError
from app.domain.nutrition.value_objects.macro_nutrients import Macronutrients


def test_valid_micronutriens():
    try:
        Macronutrients(protein_g=30, carbs_g=50, fat_g=20)
    except ValidationError:
        pytest.fail("ValidationError was raised unexpectedly")

def test_invalid_micronutriens():
    with pytest.raises(ValidationError):
        Macronutrients(protein_g=-1, carbs_g=-50, fat_g=-51)


def test_valid_calories():
    try:
        Macronutrients(protein_g=30, carbs_g=50, fat_g=20).calories()
    except ValidationError:
        pytest.fail("ValidationError was raised unexpectedly")


