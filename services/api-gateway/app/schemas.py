import uuid
from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any

from pydantic import BaseModel, Field, HttpUrl

# ==============================================================================
# Base Schemas & Enums
# ==============================================================================


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class AIProvider(str, Enum):
    SUNO = "SUNO"
    UDIO = "UDIO"


class SubscriptionTier(str, Enum):
    FREE = "FREE"
    PRO = "PRO"


# ==============================================================================
# User Schemas
# ==============================================================================


class User(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    tg_id: int
    username: Optional[str] = None
    credits: float = 0.0
    subscription_tier: SubscriptionTier = SubscriptionTier.FREE
    created_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = {"from_attributes": True}


# ==============================================================================
# Task Schemas
# ==============================================================================


class Task(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    user_id: uuid.UUID
    status: TaskStatus = TaskStatus.PENDING
    provider: AIProvider
    provider_task_id: Optional[str] = None
    input_payload: Dict[str, Any]
    created_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = {"from_attributes": True}


# ==============================================================================
# Track Schemas
# ==============================================================================


class Track(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    task_id: uuid.UUID
    s3_audio_key: str
    s3_image_key: Optional[str] = None
    duration: Optional[float] = None
    is_public: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = {"from_attributes": True}
