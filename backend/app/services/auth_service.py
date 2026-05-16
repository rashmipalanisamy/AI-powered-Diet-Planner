from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.security import get_password_hash, verify_password, create_access_token
from app.models.user import UserDocument
from app.schemas.user import UserCreate, UserResponse
from app.schemas.token import Token


class AuthService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["users"]

    async def signup(self, payload: UserCreate) -> tuple[UserResponse, Token]:
        existing = await self.collection.find_one({"email": payload.email})
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="An account with this email already exists",
            )

        user_doc = UserDocument(
            email=payload.email,
            full_name=payload.full_name,
            hashed_password=get_password_hash(payload.password),
        )
        result = await self.collection.insert_one(user_doc.to_mongo())
        user_id = str(result.inserted_id)

        token = Token(access_token=create_access_token(subject=user_id))
        user_response = UserResponse(
            id=user_id,
            email=user_doc.email,
            full_name=user_doc.full_name,
            is_active=user_doc.is_active,
            created_at=user_doc.created_at,
        )
        return user_response, token

    async def login(self, email: str, password: str) -> tuple[UserResponse, Token]:
        user = await self.collection.find_one({"email": email})
        if not user or not verify_password(password, user["hashed_password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if not user.get("is_active", True):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Account is disabled",
            )

        user_id = str(user["_id"])
        token = Token(access_token=create_access_token(subject=user_id))
        user_response = UserResponse(
            id=user_id,
            email=user["email"],
            full_name=user["full_name"],
            is_active=user["is_active"],
            created_at=user["created_at"],
        )
        return user_response, token

    async def get_user_by_id(self, user_id: str) -> UserResponse:
        user = await self.collection.find_one({"_id": ObjectId(user_id)})
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return UserResponse(
            id=str(user["_id"]),
            email=user["email"],
            full_name=user["full_name"],
            is_active=user["is_active"],
            created_at=user["created_at"],
        )

    async def ensure_indexes(self) -> None:
        await self.collection.create_index("email", unique=True)
