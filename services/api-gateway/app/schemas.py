import uuid
from datetime import datetime
from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field, HttpUrl

# ==============================================================================
# Base Schemas & Enums
# ==============================================================================


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class TaskType(str, Enum):
    GENERATE_FULL = "GENERATE_FULL"
    EXTEND_AUDIO = "EXTEND_AUDIO"
    MIDI_CONVERSION = "MIDI_CONVERSION"
    LYRICS_GENERATION = "LYRICS_GENERATION"


class SubscriptionTier(str, Enum):
    FREE = "FREE"
    PRO = "PRO"
    PREMIER = "PREMIER"


# ==============================================================================
# User Schemas
# ==============================================================================


class UserBase(BaseModel):
    tg_id: int
    username: Optional[str] = None


class UserCreate(UserBase):
    pass


class User(UserBase):
    id: uuid.UUID
    balance: float = Field(
        default=0.0, description="User's credit balance for generations."
    )
    subscription_tier: SubscriptionTier = SubscriptionTier.FREE
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ==============================================================================
# Track Schemas
# ==============================================================================


class TrackBase(BaseModel):
    title: str
    prompt: Optional[str] = Field(
        None, description="The main prompt used for generation."
    )
    tags: Optional[List[str]] = Field(
        None, description="Metadata tags like 'cinematic', 'epic'."
    )
    is_public: bool = False


class TrackCreate(TrackBase):
    task_id: uuid.UUID


class Track(TrackBase):
    id: uuid.UUID
    user_id: uuid.UUID
    task_id: uuid.UUID
    audio_url: HttpUrl
    image_url: Optional[HttpUrl] = None
    duration: Optional[float] = Field(
        None, description="Duration of the track in seconds."
    )
    created_at: datetime

    model_config = {"from_attributes": True}


# ==============================================================================
# Task Schemas
# ==============================================================================


class TaskBase(BaseModel):
    type: TaskType
    status: TaskStatus = TaskStatus.PENDING
    suno_task_id: Optional[str] = Field(
        None, description="The ID from the underlying Suno API."
    )


class TaskCreate(TaskBase):
    user_id: uuid.UUID
    prompt_payload: dict


class Task(TaskBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    tracks: List[Track] = (
        []
    )  # A task can result in multiple tracks (e.g., Clip 1, Clip 2)

    model_config = {"from_attributes": True}
