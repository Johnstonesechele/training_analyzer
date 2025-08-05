from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.training_program import TrainingType, TrainingStatus


class TrainingProgramBase(BaseModel):
    name: str
    description: Optional[str] = None
    training_type: TrainingType
    status: TrainingStatus = TrainingStatus.PLANNED
    start_date: datetime
    end_date: datetime
    duration_hours: float
    cost_per_participant: Optional[float] = None
    max_participants: Optional[int] = None
    instructor: Optional[str] = None
    location: Optional[str] = None
    objectives: Optional[str] = None
    prerequisites: Optional[str] = None
    materials_provided: bool = True
    certification_offered: bool = False


class TrainingProgramCreate(TrainingProgramBase):
    pass


class TrainingProgramUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    training_type: Optional[TrainingType] = None
    status: Optional[TrainingStatus] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    duration_hours: Optional[float] = None
    cost_per_participant: Optional[float] = None
    max_participants: Optional[int] = None
    instructor: Optional[str] = None
    location: Optional[str] = None
    objectives: Optional[str] = None
    prerequisites: Optional[str] = None
    materials_provided: Optional[bool] = None
    certification_offered: Optional[bool] = None


class TrainingProgramResponse(TrainingProgramBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True