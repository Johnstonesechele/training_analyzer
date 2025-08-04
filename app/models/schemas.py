from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum

# Enums
class TrainingStatus(str, Enum):
    ENROLLED = "enrolled"
    COMPLETED = "completed"
    DROPPED = "dropped"

class MetricType(str, Enum):
    PERFORMANCE = "performance"
    ENGAGEMENT = "engagement"
    ROI = "roi"
    TRAINING = "training"

# Base schemas
class EmployeeBase(BaseModel):
    employee_id: str
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    position: str
    manager_id: Optional[int] = None

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    hire_date: datetime
    
    class Config:
        from_attributes = True

class TrainingProgramBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: str
    duration_hours: float
    cost_per_participant: float

class TrainingProgramCreate(TrainingProgramBase):
    pass

class TrainingProgram(TrainingProgramBase):
    id: int
    created_at: datetime
    is_active: bool
    
    class Config:
        from_attributes = True

class PerformanceRecordBase(BaseModel):
    employee_id: int
    period_start: datetime
    period_end: datetime
    productivity_score: float
    quality_score: float
    efficiency_score: float
    teamwork_score: float
    overall_score: float
    notes: Optional[str] = None

    @validator('productivity_score', 'quality_score', 'efficiency_score', 'teamwork_score', 'overall_score')
    def validate_scores(cls, v):
        if not 0 <= v <= 100:
            raise ValueError('Scores must be between 0 and 100')
        return v

class PerformanceRecordCreate(PerformanceRecordBase):
    pass

class PerformanceRecord(PerformanceRecordBase):
    id: int
    recorded_at: datetime
    
    class Config:
        from_attributes = True

class EngagementSurveyBase(BaseModel):
    employee_id: int
    job_satisfaction: int
    training_satisfaction: int
    career_growth_satisfaction: int
    work_life_balance: int
    team_collaboration: int
    overall_engagement: int
    comments: Optional[str] = None

    @validator('job_satisfaction', 'training_satisfaction', 'career_growth_satisfaction', 
               'work_life_balance', 'team_collaboration', 'overall_engagement')
    def validate_ratings(cls, v):
        if not 1 <= v <= 10:
            raise ValueError('Ratings must be between 1 and 10')
        return v

class EngagementSurveyCreate(EngagementSurveyBase):
    pass

class EngagementSurvey(EngagementSurveyBase):
    id: int
    survey_date: datetime
    
    class Config:
        from_attributes = True

class ROICalculationBase(BaseModel):
    training_program_id: int
    total_cost: float
    total_benefits: float
    roi_percentage: float
    payback_period_months: float
    net_present_value: float
    assumptions: Optional[str] = None

class ROICalculationCreate(ROICalculationBase):
    pass

class ROICalculation(ROICalculationBase):
    id: int
    calculation_date: datetime
    
    class Config:
        from_attributes = True

class TrainingMetricsBase(BaseModel):
    training_program_id: int
    completion_rate: float
    average_score: float
    satisfaction_rating: float
    knowledge_retention_rate: float
    skill_improvement_rate: float
    participant_count: int

    @validator('completion_rate', 'average_score', 'satisfaction_rating', 
               'knowledge_retention_rate', 'skill_improvement_rate')
    def validate_percentages(cls, v):
        if not 0 <= v <= 100:
            raise ValueError('Percentages must be between 0 and 100')
        return v

class TrainingMetricsCreate(TrainingMetricsBase):
    pass

class TrainingMetrics(TrainingMetricsBase):
    id: int
    metric_date: datetime
    
    class Config:
        from_attributes = True

# Response schemas for analytics
class PerformanceAnalytics(BaseModel):
    employee_id: int
    employee_name: str
    department: str
    average_performance: float
    performance_trend: List[float]
    improvement_rate: float
    last_assessment_date: datetime

class EngagementAnalytics(BaseModel):
    employee_id: int
    employee_name: str
    department: str
    overall_engagement: float
    engagement_trend: List[float]
    survey_count: int
    last_survey_date: datetime

class ROIAnalytics(BaseModel):
    training_program_id: int
    program_name: str
    total_investment: float
    total_return: float
    roi_percentage: float
    payback_period: float
    net_present_value: float
    calculation_date: datetime

class DashboardMetrics(BaseModel):
    total_employees: int
    active_training_programs: int
    average_performance_score: float
    average_engagement_score: float
    total_roi_percentage: float
    completion_rate: float

class MetricResponse(BaseModel):
    success: bool
    data: List[dict]
    total_count: int
    filters_applied: dict