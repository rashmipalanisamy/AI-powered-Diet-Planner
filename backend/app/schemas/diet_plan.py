from datetime import datetime
from pydantic import BaseModel


class MealSchema(BaseModel):
    meal_type: str
    name: str
    description: str
    calories: int
    protein_g: float
    carbs_g: float
    fat_g: float
    ingredients: list[str]


class DaySchema(BaseModel):
    day_number: int
    total_calories: int
    meals: list[MealSchema]


class DietPlanResponse(BaseModel):
    id: str
    user_id: str
    target_calories: int
    dietary_preference: str
    fitness_goal: str
    preferred_cuisines: list[str] = []
    days: list[DaySchema]
    generated_at: datetime
