from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import connect_db, close_db, get_database
from app.api.routes import auth, users, profiles, diet_plan, chat
from app.services.auth_service import AuthService
from app.services.profile_service import ProfileService
from app.services.diet_plan_service import DietPlanService
from app.services.chat_service import ChatService


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()
    db = get_database()
    await AuthService(db).ensure_indexes()
    await ProfileService(db).ensure_indexes()
    await DietPlanService(db).ensure_indexes()
    await ChatService(db).ensure_indexes()
    yield
    await close_db()


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Diet Planner API — Auth + Profile + Diet Plan",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(profiles.router, prefix="/api/v1")
app.include_router(diet_plan.router, prefix="/api/v1")
app.include_router(chat.router, prefix="/api/v1")


@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok", "app": settings.APP_NAME}
