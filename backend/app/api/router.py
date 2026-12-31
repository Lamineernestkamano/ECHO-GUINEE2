from fastapi import APIRouter

from app.api.routes import contributions, health, languages

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(languages.router)
api_router.include_router(contributions.router)
