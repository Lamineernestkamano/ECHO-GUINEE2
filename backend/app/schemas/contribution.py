import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ContributionCreate(BaseModel):
    client_id: str = Field(min_length=36, max_length=36)
    language_id: uuid.UUID
    contribution_type: Literal["text", "voice", "image", "multimodal"] = "text"
    source_text: str = Field(min_length=1)
    local_text: str | None = None
    context: str | None = None


class ContributionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    client_id: str
    language_id: uuid.UUID
    contribution_type: str
    source_text: str
    local_text: str | None
    context: str | None
    status: str
    sync_status: str
    created_at: datetime
