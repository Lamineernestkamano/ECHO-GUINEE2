from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
import app.models  # noqa: F401 - registers ORM models


if settings.app_env == "development":
    Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.0", description="API de collecte linguistique ECHO GUINÉE")
app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/", tags=["root"])
def root():
    return {"name": settings.app_name, "docs": "/docs", "api": settings.api_v1_prefix}
