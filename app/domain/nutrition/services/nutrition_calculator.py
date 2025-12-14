from app.domain.nutrition.entities.user_info import UserInfo
from app.domain.nutrition.entities.nutrition_result import NutritionResult
from app.domain.nutrition.enums import Gender, ActivityFactor


class NutritionCalculator:
    """
        Domain service responsible for calculating daily nutrition needs.
    """
    def calculate(self, user: UserInfo) -> NutritionResult:
        pass

    def _calculate_bmr_Harrison_Benedict(self, user: UserInfo) -> float:
        if user.gender == user.gender.MALE:
            return 88.36 * (13.4 * user.weight_kg) + (4.8 * user.height_cm) - (5.7 * user.age)
        else:
            return 447.6 + (9.2 * user.weight_kg) + (3.1 * user.height_cm) - (4.3 * user.age)




