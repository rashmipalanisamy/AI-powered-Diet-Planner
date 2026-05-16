"""
validators.py
-------------
Reusable field-level validators for the Diet Planner profile module.
Each function raises ValueError with a human-readable message on failure.
Import via Pydantic's AfterValidator for use in Annotated type aliases.
"""

from app.models.profile import ActivityLevel, DietaryPreference, FitnessGoal, Gender


# ---------------------------------------------------------------------------
# Numeric validators
# ---------------------------------------------------------------------------

def validate_age(v: int) -> int:
    if v < 10:
        raise ValueError("Age must be at least 10 years.")
    if v > 100:
        raise ValueError("Age must be 100 years or younger.")
    return v


def validate_height(v: float) -> float:
    if v <= 0:
        raise ValueError("Height must be a positive number greater than 0 cm.")
    if v > 300:
        raise ValueError("Height cannot exceed 300 cm.")
    return round(v, 1)


def validate_weight(v: float) -> float:
    if v <= 0:
        raise ValueError("Weight must be a positive number greater than 0 kg.")
    if v > 500:
        raise ValueError("Weight cannot exceed 500 kg.")
    return round(v, 1)


# ---------------------------------------------------------------------------
# Enum validators  (Pydantic validates enums automatically, but these
# produce friendlier error messages when called from field_validators)
# ---------------------------------------------------------------------------

_GENDER_VALUES         = [e.value for e in Gender]
_ACTIVITY_VALUES       = [e.value for e in ActivityLevel]
_FITNESS_GOAL_VALUES   = [e.value for e in FitnessGoal]
_DIETARY_PREF_VALUES   = [e.value for e in DietaryPreference]


def validate_gender(v: str) -> str:
    if v not in _GENDER_VALUES:
        raise ValueError(
            f"Invalid gender '{v}'. Allowed values: {', '.join(_GENDER_VALUES)}."
        )
    return v


def validate_activity_level(v: str) -> str:
    if v not in _ACTIVITY_VALUES:
        raise ValueError(
            f"Invalid activity level '{v}'. "
            f"Allowed values: {', '.join(_ACTIVITY_VALUES)}."
        )
    return v


def validate_fitness_goal(v: str) -> str:
    if v not in _FITNESS_GOAL_VALUES:
        raise ValueError(
            f"Invalid fitness goal '{v}'. "
            f"Allowed values: {', '.join(_FITNESS_GOAL_VALUES)}."
        )
    return v


def validate_dietary_preference(v: str) -> str:
    if v not in _DIETARY_PREF_VALUES:
        raise ValueError(
            f"Invalid dietary preference '{v}'. "
            f"Allowed values: {', '.join(_DIETARY_PREF_VALUES)}."
        )
    return v


# ---------------------------------------------------------------------------
# Enum valid-value helpers (useful for frontend dropdown population)
# ---------------------------------------------------------------------------

VALID_GENDERS              = _GENDER_VALUES
VALID_ACTIVITY_LEVELS      = _ACTIVITY_VALUES
VALID_FITNESS_GOALS        = _FITNESS_GOAL_VALUES
VALID_DIETARY_PREFERENCES  = _DIETARY_PREF_VALUES
