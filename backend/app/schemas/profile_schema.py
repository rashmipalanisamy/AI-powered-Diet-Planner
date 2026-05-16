"""
profile_schema.py
-----------------
Pydantic schemas for the Dashboard Profile module.

Schemas:
  - CreateProfileRequest   → POST /api/v1/profiles/
  - UpdateProfileRequest   → PUT  /api/v1/profiles/me
  - ProfileResponse        → all GET / POST / PUT responses
"""

from datetime import datetime
from typing import Annotated, Optional

from pydantic import AfterValidator, BaseModel, Field, field_validator, model_validator

from app.models.profile import ActivityLevel, DietaryPreference, FitnessGoal, Gender
from app.utils.validators import (
    validate_age,
    validate_height,
    validate_weight,
    validate_gender,
    validate_activity_level,
    validate_fitness_goal,
    validate_dietary_preference,
)


# ---------------------------------------------------------------------------
# Reusable annotated types — constraints + validator wired in one place
# ---------------------------------------------------------------------------

NameField   = Annotated[str,   Field(min_length=2, max_length=80, description="Full display name")]
AgeField    = Annotated[int,   AfterValidator(validate_age),
                               Field(ge=10, le=100,               description="Age in years (10–100)")]
HeightField = Annotated[float, AfterValidator(validate_height),
                               Field(gt=0,  le=300,               description="Height in centimetres, must be > 0")]
WeightField = Annotated[float, AfterValidator(validate_weight),
                               Field(gt=0,  le=500,               description="Weight in kilograms, must be > 0")]
CuisineList = Annotated[list[str], Field(default_factory=list, max_length=10,
                                         description="Up to 10 preferred cuisines")]
AllergyList = Annotated[list[str], Field(default_factory=list, max_length=20,
                                         description="Up to 20 allergens or dietary restrictions")]


# ---------------------------------------------------------------------------
# Shared helper (applied in both Create and Update schemas)
# ---------------------------------------------------------------------------

def _sanitise_string_list(v: list | None) -> list[str] | None:
    """Strip whitespace and drop empty strings from list fields."""
    if v is None:
        return v
    return [item.strip() for item in v if str(item).strip()]


# ---------------------------------------------------------------------------
# CreateProfileRequest
# ---------------------------------------------------------------------------

class CreateProfileRequest(BaseModel):
    """
    All fields are **required** when creating a profile for the first time.

    Example request body:
    ```json
    {
        "name": "Jane Doe",
        "age": 28,
        "gender": "female",
        "height_cm": 165.0,
        "weight_kg": 62.0,
        "activity_level": "moderately_active",
        "fitness_goal": "lose_weight",
        "dietary_preference": "vegetarian",
        "preferred_cuisines": ["Indian", "Mediterranean", "Thai"],
        "allergies": ["peanuts", "gluten"]
    }
    ```
    """

    name: NameField
    age: AgeField
    gender: Gender
    height_cm: HeightField
    weight_kg: WeightField
    activity_level: ActivityLevel
    fitness_goal: FitnessGoal
    dietary_preference: DietaryPreference
    preferred_cuisines: CuisineList = Field(default_factory=list)
    allergies: AllergyList = Field(default_factory=list)

    # -- Validators ----------------------------------------------------------

    @field_validator("name", mode="before")
    @classmethod
    def strip_name(cls, v: str) -> str:
        return v.strip()

    @field_validator("gender", mode="before")
    @classmethod
    def check_gender(cls, v: str) -> str:
        return validate_gender(v)

    @field_validator("activity_level", mode="before")
    @classmethod
    def check_activity_level(cls, v: str) -> str:
        return validate_activity_level(v)

    @field_validator("fitness_goal", mode="before")
    @classmethod
    def check_fitness_goal(cls, v: str) -> str:
        return validate_fitness_goal(v)

    @field_validator("dietary_preference", mode="before")
    @classmethod
    def check_dietary_preference(cls, v: str) -> str:
        return validate_dietary_preference(v)

    @field_validator("preferred_cuisines", "allergies", mode="before")
    @classmethod
    def sanitise_lists(cls, v: list) -> list[str]:
        return _sanitise_string_list(v) or []

    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Jane Doe",
                "age": 28,
                "gender": "female",
                "height_cm": 165.0,
                "weight_kg": 62.0,
                "activity_level": "moderately_active",
                "fitness_goal": "lose_weight",
                "dietary_preference": "vegetarian",
                "preferred_cuisines": ["Indian", "Mediterranean"],
                "allergies": ["peanuts"],
            }
        }
    }


# ---------------------------------------------------------------------------
# UpdateProfileRequest
# ---------------------------------------------------------------------------

class UpdateProfileRequest(BaseModel):
    """
    All fields are **optional** — send only the fields you want to change.
    At least one field must be provided.

    Example request body (partial update):
    ```json
    {
        "weight_kg": 60.5,
        "fitness_goal": "maintain_weight"
    }
    ```
    """

    name: Optional[NameField] = None
    age: Optional[AgeField] = None
    gender: Optional[Gender] = None
    height_cm: Optional[HeightField] = None
    weight_kg: Optional[WeightField] = None
    activity_level: Optional[ActivityLevel] = None
    fitness_goal: Optional[FitnessGoal] = None
    dietary_preference: Optional[DietaryPreference] = None
    preferred_cuisines: Optional[CuisineList] = None
    allergies: Optional[AllergyList] = None

    # -- Validators ----------------------------------------------------------

    @field_validator("name", mode="before")
    @classmethod
    def strip_name(cls, v: str | None) -> str | None:
        return v.strip() if v else v

    @field_validator("gender", mode="before")
    @classmethod
    def check_gender(cls, v: str | None) -> str | None:
        return validate_gender(v) if v is not None else v

    @field_validator("activity_level", mode="before")
    @classmethod
    def check_activity_level(cls, v: str | None) -> str | None:
        return validate_activity_level(v) if v is not None else v

    @field_validator("fitness_goal", mode="before")
    @classmethod
    def check_fitness_goal(cls, v: str | None) -> str | None:
        return validate_fitness_goal(v) if v is not None else v

    @field_validator("dietary_preference", mode="before")
    @classmethod
    def check_dietary_preference(cls, v: str | None) -> str | None:
        return validate_dietary_preference(v) if v is not None else v

    @field_validator("preferred_cuisines", "allergies", mode="before")
    @classmethod
    def sanitise_lists(cls, v: list | None) -> list[str] | None:
        return _sanitise_string_list(v)

    @model_validator(mode="after")
    def at_least_one_field(self) -> "UpdateProfileRequest":
        provided = {k for k, v in self.model_dump().items() if v is not None}
        if not provided:
            raise ValueError("At least one field must be provided for update.")
        return self

    model_config = {
        "json_schema_extra": {
            "example": {
                "weight_kg": 60.5,
                "fitness_goal": "maintain_weight",
                "preferred_cuisines": ["Indian", "Mediterranean", "Japanese"],
            }
        }
    }


# ---------------------------------------------------------------------------
# ProfileResponse
# ---------------------------------------------------------------------------

class ProfileResponse(BaseModel):
    """
    Returned by POST /profiles/, GET /profiles/me, and PUT /profiles/me.
    Includes server-computed fields (bmi, bmi_category, daily_calories).

    Example response:
    ```json
    {
        "id": "6650e1a2f3d9c4e5b7a8d123",
        "user_id": "6650e1a2f3d9c4e5b7a8d000",
        "name": "Jane Doe",
        "age": 28,
        "gender": "female",
        "height_cm": 165.0,
        "weight_kg": 62.0,
        "activity_level": "moderately_active",
        "fitness_goal": "lose_weight",
        "dietary_preference": "vegetarian",
        "preferred_cuisines": ["Indian", "Mediterranean"],
        "allergies": ["peanuts"],
        "bmi": 22.8,
        "bmi_category": "Normal weight",
        "daily_calories": 1648,
        "created_at": "2026-05-16T11:42:00Z",
        "updated_at": "2026-05-16T11:42:00Z"
    }
    ```
    """

    # -- Stored fields -------------------------------------------------------
    id: str = Field(description="Profile document ID")
    user_id: str = Field(description="Owner's user ID")
    name: str
    age: int
    gender: Gender
    height_cm: float
    weight_kg: float
    activity_level: ActivityLevel
    fitness_goal: FitnessGoal
    dietary_preference: DietaryPreference
    preferred_cuisines: list[str]
    allergies: list[str]

    # -- Computed fields (derived, not stored in DB) -------------------------
    bmi: float = Field(description="Body Mass Index rounded to 1 decimal place")
    bmi_category: str = Field(description="Underweight / Normal weight / Overweight / Obese")
    daily_calories: int = Field(description="Goal-adjusted daily calorie target (kcal)")

    # -- Timestamps ----------------------------------------------------------
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True,
        "json_schema_extra": {
            "example": {
                "id": "6650e1a2f3d9c4e5b7a8d123",
                "user_id": "6650e1a2f3d9c4e5b7a8d000",
                "name": "Jane Doe",
                "age": 28,
                "gender": "female",
                "height_cm": 165.0,
                "weight_kg": 62.0,
                "activity_level": "moderately_active",
                "fitness_goal": "lose_weight",
                "dietary_preference": "vegetarian",
                "preferred_cuisines": ["Indian", "Mediterranean"],
                "allergies": ["peanuts"],
                "bmi": 22.8,
                "bmi_category": "Normal weight",
                "daily_calories": 1648,
                "created_at": "2026-05-16T11:42:00Z",
                "updated_at": "2026-05-16T11:42:00Z",
            }
        },
    }
