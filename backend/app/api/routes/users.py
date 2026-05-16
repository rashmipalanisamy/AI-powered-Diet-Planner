from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.schemas.user import UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse, summary="Get current authenticated user")
async def get_me(current_user: Annotated[UserResponse, Depends(get_current_user)]) -> UserResponse:
    return current_user
