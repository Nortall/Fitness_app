from pydantic import BaseModel, field_validator, Field

class Macronutrients(BaseModel):
    protein_g: int = Field(ge=0)
    carbs_g: int = Field(ge=0)
    fat_g: int = Field(ge=0)


    def calories(self) -> int:
        return self.protein_g * 4 + self.carbs_g * 4 + self.fat_g * 4