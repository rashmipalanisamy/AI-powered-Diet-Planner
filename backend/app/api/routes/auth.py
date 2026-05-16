from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.api.deps import get_auth_service
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.schemas.token import Token
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


class AuthResponse:
    """Combined user + token response."""
    pass


from pydantic import BaseModel


class SignupResponse(BaseModel):
    user: UserResponse
    token: Token


class LoginResponse(BaseModel):
    user: UserResponse
    token: Token


@router.post(
    "/signup",
    response_model=SignupResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
async def signup(
    payload: UserCreate,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
) -> SignupResponse:
    user, token = await auth_service.signup(payload)
    return SignupResponse(user=user, token=token)


@router.post(
    "/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
    summary="Login and receive JWT",
)
async def login(
    payload: UserLogin,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
) -> LoginResponse:
    user, token = await auth_service.login(payload.email, payload.password)
    return LoginResponse(user=user, token=token)
