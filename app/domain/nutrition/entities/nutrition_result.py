from datetime import datetime
from pydantic import BaseModel, field_validator, model_validator, Field
from app.domain.nutrition.value_objects.macro_nutrients import Macronutrients

class NutritionResult(BaseModel):
    id : int
    user_id: int
    bmr: float
    tdee: float
    macronutrients: Macronutrients
    create_at: datetime = datetime.now()