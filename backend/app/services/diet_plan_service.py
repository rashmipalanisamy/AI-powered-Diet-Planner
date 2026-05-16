import random
from datetime import datetime, timezone
from hashlib import md5

from bson import ObjectId
from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.data.meal_library import ALL_MEALS, MealOption
from app.models.diet_plan import DietPlanDocument, DayDocument, MealDocument
from app.schemas.diet_plan import DietPlanResponse
from app.schemas.user import UserResponse


# ── Calorie split ratios ────────────────────────────────────────────────────

MEAL_RATIOS = {
    "breakfast": 0.25,
    "lunch":     0.35,
    "dinner":    0.30,
    "snack":     0.10,
}


def _seed_rng(user_id: str, day: int, ts: int) -> random.Random:
    """Deterministic per user+day+generation."""
    raw = md5(f"{user_id}:{day}:{ts}".encode()).hexdigest()
    return random.Random(int(raw, 16) % (2 ** 32))


def _filter_meals(
    meals: list[MealOption],
    preference: str,
    allergies: list[str],
    preferred_cuisines: list[str],
) -> list[MealOption]:
    suitable = [m for m in meals if preference in m.suitable_for]
    if allergies:
        lower_allergies = [a.lower() for a in allergies]
        suitable = [
            m for m in suitable
            if not any(allergen in " ".join(m.ingredients).lower() for allergen in lower_allergies)
        ]
    if not preferred_cuisines:
        return suitable
    # Pass 1: meals matching preferred cuisines
    cuisine_filtered = [m for m in suitable if m.cuisine in preferred_cuisines]
    # Pass 2: fall back to all suitable meals if cuisine pass yields nothing for a type
    return cuisine_filtered if cuisine_filtered else suitable


def _pick_meal(
    candidates: list[MealOption],
    meal_type: str,
    target_cal: int,
    rng: random.Random,
    recent_ids: set[str],
) -> MealOption:
    typed = [m for m in candidates if m.meal_type == meal_type]
    # Prefer meals not seen recently
    fresh = [m for m in typed if m.id not in recent_ids] or typed
    # Sort by closeness to target, take top-5 for variety
    fresh.sort(key=lambda m: abs(m.calories - target_cal))
    pool = fresh[:5]
    return rng.choice(pool)


def _build_day(
    day_num: int,
    calorie_target: int,
    preference: str,
    allergies: list[str],
    preferred_cuisines: list[str],
    user_id: str,
    ts: int,
    recent_ids: dict[str, set[str]],
) -> DayDocument:
    rng = _seed_rng(user_id, day_num, ts)
    candidates = _filter_meals(ALL_MEALS, preference, allergies, preferred_cuisines)

    meals: list[MealDocument] = []
    for meal_type, ratio in MEAL_RATIOS.items():
        target = int(calorie_target * ratio)
        picked = _pick_meal(candidates, meal_type, target, rng, recent_ids.get(meal_type, set()))
        recent_ids.setdefault(meal_type, set()).add(picked.id)
        # Keep a rolling window of 7 meals to avoid repetition
        if len(recent_ids[meal_type]) > 7:
            recent_ids[meal_type].pop()
        meals.append(MealDocument(
            meal_type=meal_type,
            name=picked.name,
            description=picked.description,
            calories=picked.calories,
            protein_g=picked.protein_g,
            carbs_g=picked.carbs_g,
            fat_g=picked.fat_g,
            ingredients=picked.ingredients,
        ))

    total = sum(m.calories for m in meals)
    return DayDocument(day_number=day_num, total_calories=total, meals=meals)


def _doc_to_response(doc: dict) -> DietPlanResponse:
    return DietPlanResponse(
        id=str(doc["_id"]),
        user_id=str(doc["user_id"]),
        target_calories=doc["target_calories"],
        dietary_preference=doc["dietary_preference"],
        fitness_goal=doc["fitness_goal"],
        preferred_cuisines=doc.get("preferred_cuisines", []),
        days=doc["days"],
        generated_at=doc["generated_at"],
    )


class DietPlanService:
    def __init__(self, db: AsyncIOMotorDatabase) -> None:
        self.collection = db["diet_plans"]

    async def ensure_indexes(self) -> None:
        await self.collection.create_index("user_id", unique=True)

    async def generate(self, current_user: UserResponse, profile: dict) -> DietPlanResponse:
        calorie_target: int = profile["daily_calories"]
        dietary_preference: str = profile["dietary_preference"]
        fitness_goal: str = profile["fitness_goal"]
        allergies: list[str] = profile.get("allergies", [])
        preferred_cuisines: list[str] = profile.get("preferred_cuisines", [])

        ts = int(datetime.now(timezone.utc).timestamp())
        recent_ids: dict[str, set[str]] = {}

        days = [
            _build_day(day, calorie_target, dietary_preference, allergies, preferred_cuisines, current_user.id, ts, recent_ids)
            for day in range(1, 31)
        ]

        plan_doc = DietPlanDocument(
            user_id=current_user.id,
            target_calories=calorie_target,
            dietary_preference=dietary_preference,
            fitness_goal=fitness_goal,
            preferred_cuisines=preferred_cuisines,
            days=days,
        )

        # Upsert — replaces any existing plan for this user
        mongo_data = plan_doc.to_mongo()
        mongo_data.pop("_id", None)
        await self.collection.replace_one(
            {"user_id": ObjectId(current_user.id)},
            mongo_data,
            upsert=True,
        )
        saved = await self.collection.find_one({"user_id": ObjectId(current_user.id)})
        return _doc_to_response(saved)

    async def get_plan(self, user_id: str) -> DietPlanResponse:
        doc = await self.collection.find_one({"user_id": ObjectId(user_id)})
        if not doc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No diet plan found. Please generate one.")
        return _doc_to_response(doc)

    async def delete_plan(self, user_id: str) -> None:
        await self.collection.delete_one({"user_id": ObjectId(user_id)})
