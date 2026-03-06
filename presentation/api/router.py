from fastapi import APIRouter
from .routes import health_routes
from .routes import user_routes

api_router = APIRouter()

api_router.include_router(
    health_routes.router,
    prefix="/health",
    tags=["Health"]
)

api_router.include_router(
    user_routes.router,
    prefix="/users",
    tags=["User"]
)