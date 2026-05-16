from typing import Annotated

from fastapi import APIRouter, Depends, status
from bson import ObjectId

from app.api.deps import get_current_user, get_db
from app.schemas.diet_plan import DietPlanResponse
from app.schemas.user import UserResponse
from app.services.diet_plan_service import DietPlanService
from app.services.profile_service import ProfileService
from motor.motor_asyncio import AsyncIOMotorDatabase

router = APIRouter(prefix="/diet-plan", tags=["diet-plan"])


def get_diet_plan_service(db: Annotated[AsyncIOMotorDatabase, Depends(get_db)]) -> DietPlanService:
    return DietPlanService(db)


def get_profile_service(db: Annotated[AsyncIOMotorDatabase, Depends(get_db)]) -> ProfileService:
    return ProfileService(db)


@router.post(
    "/generate",
    response_model=DietPlanResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Generate a 30-day personalised diet plan",
)
async def generate_diet_plan(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    diet_service: Annotated[DietPlanService, Depends(get_diet_plan_service)],
    profile_service: Annotated[ProfileService, Depends(get_profile_service)],
    db: Annotated[AsyncIOMotorDatabase, Depends(get_db)],
) -> DietPlanResponse:
    # Fetch raw profile doc for calorie target and allergies
    profile_doc = await db["profiles"].find_one({"user_id": ObjectId(current_user.id)})
    if not profile_doc:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Profile not found. Create your profile first.")

    # Build lightweight profile dict for the generator
    from app.models.profile import ProfileDocument, ActivityLevel, FitnessGoal
    profile_obj = ProfileDocument(
        _id=str(profile_doc["_id"]),
        user_id=str(profile_doc["user_id"]),
        **{k: v for k, v in profile_doc.items() if k not in ("_id", "user_id")},
    )
    profile_dict = {
        "daily_calories": profile_obj.daily_calories,
        "dietary_preference": profile_doc["dietary_preference"],
        "fitness_goal": profile_doc["fitness_goal"],
        "allergies": profile_doc.get("allergies", []),
        "preferred_cuisines": profile_doc.get("preferred_cuisines", []),
    }
    return await diet_service.generate(current_user, profile_dict)


@router.get(
    "/me",
    response_model=DietPlanResponse,
    summary="Get current user's saved diet plan",
)
async def get_my_diet_plan(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    diet_service: Annotated[DietPlanService, Depends(get_diet_plan_service)],
) -> DietPlanResponse:
    return await diet_service.get_plan(current_user.id)


@router.delete(
    "/me",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete current user's diet plan",
)
async def delete_my_diet_plan(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    diet_service: Annotated[DietPlanService, Depends(get_diet_plan_service)],
) -> None:
    await diet_service.delete_plan(current_user.id)
