from pydantic import BaseModel, field_validator, model_validator, Field


class MacroDistribution(BaseModel):
    protein_pct: int = Field(ge=0, le=100)
    carbs_pct: int = Field(ge=0, le=100)
    fat_pct: int = Field(ge=0, le=100)


    @model_validator(mode="after")
    def validate_total(self):
        total = self.protein_pct + self.carbs_pct + self.fat_pct
        if total != 100:
            raise ValueError("Total percentage must equal 100")
        return self
