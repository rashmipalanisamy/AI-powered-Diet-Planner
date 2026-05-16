from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from bson import ObjectId
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------

class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class ActivityLevel(str, Enum):
    SEDENTARY = "sedentary"               # Little or no exercise
    LIGHTLY_ACTIVE = "lightly_active"     # Light exercise 1-3 days/week
    MODERATELY_ACTIVE = "moderately_active"  # Moderate exercise 3-5 days/week
    VERY_ACTIVE = "very_active"           # Hard exercise 6-7 days/week
    EXTRA_ACTIVE = "extra_active"         # Very hard exercise + physical job


class FitnessGoal(str, Enum):
    LOSE_WEIGHT = "lose_weight"
    MAINTAIN_WEIGHT = "maintain_weight"
    GAIN_WEIGHT = "gain_weight"
    BUILD_MUSCLE = "build_muscle"
    IMPROVE_ENDURANCE = "improve_endurance"


class DietaryPreference(str, Enum):
    OMNIVORE = "omnivore"
    VEGETARIAN = "vegetarian"
    VEGAN = "vegan"
    PESCATARIAN = "pescatarian"
    KETO = "keto"
    PALEO = "paleo"
    MEDITERRANEAN = "mediterranean"


# ---------------------------------------------------------------------------
# Activity & Goal multipliers (used by calorie calculator)
# ---------------------------------------------------------------------------

ACTIVITY_MULTIPLIERS: dict[ActivityLevel, float] = {
    ActivityLevel.SEDENTARY: 1.2,
    ActivityLevel.LIGHTLY_ACTIVE: 1.375,
    ActivityLevel.MODERATELY_ACTIVE: 1.55,
    ActivityLevel.VERY_ACTIVE: 1.725,
    ActivityLevel.EXTRA_ACTIVE: 1.9,
}

GOAL_CALORIE_DELTA: dict[FitnessGoal, int] = {
    FitnessGoal.LOSE_WEIGHT: -500,
    FitnessGoal.MAINTAIN_WEIGHT: 0,
    FitnessGoal.GAIN_WEIGHT: 500,
    FitnessGoal.BUILD_MUSCLE: 300,
    FitnessGoal.IMPROVE_ENDURANCE: 200,
}


# ---------------------------------------------------------------------------
# MongoDB Document
# ---------------------------------------------------------------------------

class ProfileDocument(BaseModel):
    """
    Represents the MongoDB profile document.

    Example document stored in 'profiles' collection:
    {
        "_id": ObjectId("..."),
        "user_id": ObjectId("..."),   ← references users._id
        "name": "Jane Doe",
        "age": 28,
        "gender": "female",
        "height_cm": 165.0,
        "weight_kg": 62.0,
        "activity_level": "moderately_active",
        "fitness_goal": "lose_weight",
        "dietary_preference": "vegetarian",
        "preferred_cuisines": ["Indian", "Mediterranean"],
        "allergies": ["peanuts", "gluten"],
        "created_at": ISODate("2026-05-16T..."),
        "updated_at": ISODate("2026-05-16T...")
    }
    """

    id: Optional[str] = Field(default=None, alias="_id")
    user_id: str                                   # FK → users._id
    name: str
    age: int
    gender: Gender
    height_cm: float                               # stored in centimetres
    weight_kg: float                               # stored in kilograms
    activity_level: ActivityLevel
    fitness_goal: FitnessGoal
    dietary_preference: DietaryPreference
    preferred_cuisines: list[str] = Field(default_factory=list)
    allergies: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    model_config = {"populate_by_name": True, "use_enum_values": True}

    # ------------------------------------------------------------------
    # Computed helpers (not stored — derived on read)
    # ------------------------------------------------------------------

    @property
    def bmi(self) -> float:
        """Body Mass Index = weight(kg) / height(m)²"""
        height_m = self.height_cm / 100
        return round(self.weight_kg / (height_m ** 2), 1)

    @property
    def bmi_category(self) -> str:
        b = self.bmi
        if b < 18.5:
            return "Underweight"
        if b < 25.0:
            return "Normal weight"
        if b < 30.0:
            return "Overweight"
        return "Obese"

    @property
    def daily_calories(self) -> int:
        """
        Mifflin-St Jeor BMR → TDEE → goal-adjusted target.
        Male:   BMR = 10w + 6.25h - 5a + 5
        Female: BMR = 10w + 6.25h - 5a - 161
        Other:  average of both formulas
        """
        w, h, a = self.weight_kg, self.height_cm, self.age
        bmr_male   = 10 * w + 6.25 * h - 5 * a + 5
        bmr_female = 10 * w + 6.25 * h - 5 * a - 161

        if self.gender == Gender.MALE:
            bmr = bmr_male
        elif self.gender == Gender.FEMALE:
            bmr = bmr_female
        else:
            bmr = (bmr_male + bmr_female) / 2

        tdee  = bmr * ACTIVITY_MULTIPLIERS[ActivityLevel(self.activity_level)]
        delta = GOAL_CALORIE_DELTA[FitnessGoal(self.fitness_goal)]
        return max(1200, round(tdee + delta))

    # ------------------------------------------------------------------
    # MongoDB serialisation
    # ------------------------------------------------------------------

    def to_mongo(self) -> dict:
        data = self.model_dump(by_alias=True, exclude_none=True)
        # Convert string IDs to ObjectId for MongoDB storage
        if "_id" in data and data["_id"] is not None:
            data["_id"] = ObjectId(data["_id"])
        data["user_id"] = ObjectId(data["user_id"])
        return data
