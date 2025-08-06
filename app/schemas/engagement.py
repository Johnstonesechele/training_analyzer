from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.engagement import EngagementType


class EngagementBase(BaseModel):
    employee_id: int
    training_program_id: int
    engagement_type: EngagementType
    assessment_date: datetime
    participation_rate: Optional[float] = None
    attendance_rate: Optional[float] = None
    completion_rate: Optional[float] = None
    interaction_score: Optional[float] = None
    satisfaction_score: Optional[float] = None
    time_spent_training: Optional[float] = None
    sessions_attended: Optional[int] = None
    total_sessions: Optional[int] = None
    questions_asked: Optional[int] = None
    assignments_completed: Optional[int] = None
    group_activities_participated: Optional[int] = None
    training_feedback: Optional[str] = None
    instructor_rating: Optional[float] = None
    material_rating: Optional[float] = None
    overall_experience_rating: Optional[float] = None
    would_recommend: Optional[bool] = None
    found_valuable: Optional[bool] = None
    needs_improvement: Optional[bool] = None


class EngagementCreate(EngagementBase):
    pass


class EngagementUpdate(BaseModel):
    engagement_type: Optional[EngagementType] = None
    assessment_date: Optional[datetime] = None
    participation_rate: Optional[float] = None
    attendance_rate: Optional[float] = None
    completion_rate: Optional[float] = None
    interaction_score: Optional[float] = None
    satisfaction_score: Optional[float] = None
    time_spent_training: Optional[float] = None
    sessions_attended: Optional[int] = None
    total_sessions: Optional[int] = None
    questions_asked: Optional[int] = None
    assignments_completed: Optional[int] = None
    group_activities_participated: Optional[int] = None
    training_feedback: Optional[str] = None
    instructor_rating: Optional[float] = None
    material_rating: Optional[float] = None
    overall_experience_rating: Optional[float] = None
    would_recommend: Optional[bool] = None
    found_valuable: Optional[bool] = None
    needs_improvement: Optional[bool] = None


class EngagementResponse(EngagementBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True