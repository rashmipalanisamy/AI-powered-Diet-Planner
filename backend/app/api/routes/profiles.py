from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.api.deps import get_current_user, get_db
from app.schemas.profile_schema import CreateProfileRequest, UpdateProfileRequest, ProfileResponse
from app.schemas.user import UserResponse
from app.services.profile_service import ProfileService
from motor.motor_asyncio import AsyncIOMotorDatabase

router = APIRouter(prefix="/profiles", tags=["profiles"])


def get_profile_service(db: Annotated[AsyncIOMotorDatabase, Depends(get_db)]) -> ProfileService:
    return ProfileService(db)


@router.post(
    "/",
    response_model=ProfileResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create user profile",
)
async def create_profile(
    payload: CreateProfileRequest,
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    service: Annotated[ProfileService, Depends(get_profile_service)],
) -> ProfileResponse:
    return await service.create_profile(current_user.id, payload)


@router.get(
    "/me",
    response_model=ProfileResponse,
    summary="Get current user's profile",
)
async def get_my_profile(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    service: Annotated[ProfileService, Depends(get_profile_service)],
) -> ProfileResponse:
    return await service.get_profile(current_user.id)


@router.put(
    "/me",
    response_model=ProfileResponse,
    summary="Update current user's profile",
)
async def update_my_profile(
    payload: UpdateProfileRequest,
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    service: Annotated[ProfileService, Depends(get_profile_service)],
) -> ProfileResponse:
    return await service.update_profile(current_user.id, payload)


@router.delete(
    "/me",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete current user's profile",
)
async def delete_my_profile(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    service: Annotated[ProfileService, Depends(get_profile_service)],
) -> None:
    await service.delete_profile(current_user.id)
