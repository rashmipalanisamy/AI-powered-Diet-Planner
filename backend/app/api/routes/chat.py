from typing import Annotated

from fastapi import APIRouter, Depends, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.api.deps import get_current_user, get_db
from app.schemas.chat import ChatRequest, ChatResponse, MessageSchema
from app.schemas.user import UserResponse
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["chat"])


def get_chat_service(db: Annotated[AsyncIOMotorDatabase, Depends(get_db)]) -> ChatService:
    return ChatService(db)


@router.post(
    "/message",
    response_model=ChatResponse,
    summary="Send a message to the diet assistant (RAG)",
)
async def send_message(
    request: ChatRequest,
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> ChatResponse:
    response = await chat_service.chat(current_user.id, request.message)
    return ChatResponse(response=response)


@router.get(
    "/history",
    response_model=list[MessageSchema],
    summary="Get current user's chat history",
)
async def get_history(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> list[MessageSchema]:
    return await chat_service.get_history_response(current_user.id)


@router.delete(
    "/history",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Clear current user's chat history",
)
async def clear_history(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> None:
    await chat_service.clear_history(current_user.id)
