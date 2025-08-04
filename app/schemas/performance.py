from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.performance import PerformanceType


class PerformanceBase(BaseModel):
    employee_id: int
    training_program_id: Optional[int] = None
    performance_type: PerformanceType
    assessment_date: datetime
    skill_score: Optional[float] = None
    productivity_score: Optional[float] = None
    quality_score: Optional[float] = None
    efficiency_score: Optional[float] = None
    overall_score: Optional[float] = None
    tasks_completed: Optional[int] = None
    errors_made: Optional[int] = None
    time_to_complete: Optional[float] = None
    customer_satisfaction: Optional[float] = None
    supervisor_feedback: Optional[str] = None
    self_assessment: Optional[str] = None
    improvement_areas: Optional[str] = None


class PerformanceCreate(PerformanceBase):
    pass


class PerformanceUpdate(BaseModel):
    training_program_id: Optional[int] = None
    performance_type: Optional[PerformanceType] = None
    assessment_date: Optional[datetime] = None
    skill_score: Optional[float] = None
    productivity_score: Optional[float] = None
    quality_score: Optional[float] = None
    efficiency_score: Optional[float] = None
    overall_score: Optional[float] = None
    tasks_completed: Optional[int] = None
    errors_made: Optional[int] = None
    time_to_complete: Optional[float] = None
    customer_satisfaction: Optional[float] = None
    supervisor_feedback: Optional[str] = None
    self_assessment: Optional[str] = None
    improvement_areas: Optional[str] = None


class PerformanceResponse(PerformanceBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True