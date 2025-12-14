from datetime import datetime
from pydantic import BaseModel, field_validator, Field
from app.domain.nutrition.value_objects.macro_nutrients import Macronutrients

class Meal:
    name: str = Field(max_length=100)
    kcal: int = Field(ge=0)
    micronutrients = Macronutrients
    create_at: datetime = datetime.now()


