from pydantic import BaseModel, field_validator, Field
from app.domain.nutrition.enums import Gender, ActivityFactor
from app.domain.nutrition.value_objects.macro_distribution import MacroDistribution


class UserInfo(BaseModel):
    user_id : int
    gender: Gender
    age: int = Field(ge=0, le=100)
    height_cm : int = Field(ge=0, le=300)
    weight_kg : int = Field(ge=0, le=650)
    activity_factor = ActivityFactor
    macro_distribution = MacroDistribution

