from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.profile import ProfileDocument
from app.schemas.profile_schema import CreateProfileRequest, UpdateProfileRequest, ProfileResponse


def _doc_to_response(doc: dict) -> ProfileResponse:
    """Convert a raw MongoDB document → ProfileResponse (with computed fields)."""
    profile = ProfileDocument(
        _id=str(doc["_id"]),
        user_id=str(doc["user_id"]),
        name=doc["name"],
        age=doc["age"],
        gender=doc["gender"],
        height_cm=doc["height_cm"],
        weight_kg=doc["weight_kg"],
        activity_level=doc["activity_level"],
        fitness_goal=doc["fitness_goal"],
        dietary_preference=doc["dietary_preference"],
        preferred_cuisines=doc.get("preferred_cuisines", []),
        allergies=doc.get("allergies", []),
        created_at=doc["created_at"],
        updated_at=doc["updated_at"],
    )
    return ProfileResponse(
        id=str(doc["_id"]),
        user_id=str(doc["user_id"]),
        name=profile.name,
        age=profile.age,
        gender=profile.gender,
        height_cm=profile.height_cm,
        weight_kg=profile.weight_kg,
        activity_level=profile.activity_level,
        fitness_goal=profile.fitness_goal,
        dietary_preference=profile.dietary_preference,
        preferred_cuisines=profile.preferred_cuisines,
        allergies=profile.allergies,
        bmi=profile.bmi,
        bmi_category=profile.bmi_category,
        daily_calories=profile.daily_calories,
        created_at=profile.created_at,
        updated_at=profile.updated_at,
    )


class ProfileService:
    def __init__(self, db: AsyncIOMotorDatabase) -> None:
        self.collection = db["profiles"]

    # ------------------------------------------------------------------
    # Index setup (called once on startup)
    # ------------------------------------------------------------------

    async def ensure_indexes(self) -> None:
        # One profile per user — enforce at DB level
        await self.collection.create_index("user_id", unique=True)

    # ------------------------------------------------------------------
    # CRUD operations
    # ------------------------------------------------------------------

    async def create_profile(self, user_id: str, payload: CreateProfileRequest) -> ProfileResponse:
        existing = await self.collection.find_one({"user_id": ObjectId(user_id)})
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Profile already exists for this user. Use PUT to update.",
            )

        profile_doc = ProfileDocument(
            user_id=user_id,
            **payload.model_dump(),
        )
        result = await self.collection.insert_one(profile_doc.to_mongo())
        created = await self.collection.find_one({"_id": result.inserted_id})
        return _doc_to_response(created)

    async def get_profile(self, user_id: str) -> ProfileResponse:
        doc = await self.collection.find_one({"user_id": ObjectId(user_id)})
        if not doc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Profile not found. Please create your profile first.",
            )
        return _doc_to_response(doc)

    async def update_profile(self, user_id: str, payload: UpdateProfileRequest) -> ProfileResponse:
        doc = await self.collection.find_one({"user_id": ObjectId(user_id)})
        if not doc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Profile not found. Please create your profile first.",
            )

        # Only update fields that were explicitly sent
        update_data = payload.model_dump(exclude_none=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="No fields provided for update.",
            )

        update_data["updated_at"] = datetime.now(timezone.utc)

        await self.collection.update_one(
            {"user_id": ObjectId(user_id)},
            {"$set": update_data},
        )
        updated = await self.collection.find_one({"user_id": ObjectId(user_id)})
        return _doc_to_response(updated)

    async def delete_profile(self, user_id: str) -> None:
        result = await self.collection.delete_one({"user_id": ObjectId(user_id)})
        if result.deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Profile not found.",
            )
