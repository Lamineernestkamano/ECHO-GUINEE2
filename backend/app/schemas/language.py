import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class LanguageCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    code: str | None = Field(default=None, max_length=20)
    description: str | None = None


class LanguageRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    code: str | None
    description: str | None
    is_active: bool
    created_at: datetime
