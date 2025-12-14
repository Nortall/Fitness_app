from enum import Enum

class Gender(Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"

class ActivityFactor(Enum):
    SEDENTARY = 1.2
    LIGHT = 1.375
    MODERATE = 1.55
    HIGH = 1.725
    EXTREME = 1.9

    @classmethod
    def get_factor(cls, value: str) -> float:
        return cls[value.upper()].value
