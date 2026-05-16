from datetime import datetime, timezone
from typing import Optional
from bson import ObjectId
from pydantic import BaseModel, Field


class MealDocument(BaseModel):
    meal_type: str
    name: str
    description: str
    calories: int
    protein_g: float
    carbs_g: float
    fat_g: float
    ingredients: list[str]


class DayDocument(BaseModel):
    day_number: int
    total_calories: int
    meals: list[MealDocument]


class DietPlanDocument(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    user_id: str
    target_calories: int
    dietary_preference: str
    fitness_goal: str
    preferred_cuisines: list[str] = Field(default_factory=list)
    days: list[DayDocument]
    generated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    model_config = {"populate_by_name": True}

    def to_mongo(self) -> dict:
        data = self.model_dump(by_alias=True, exclude_none=True)
        if "_id" in data and data["_id"] is not None:
            data["_id"] = ObjectId(data["_id"])
        data["user_id"] = ObjectId(data["user_id"])
        return data
