from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum

class EmployeeStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    TERMINATED = "terminated"

class TrainingStatus(str, Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class AssessmentType(str, Enum):
    PRE_TRAINING = "pre_training"
    POST_TRAINING = "post_training"
    FOLLOW_UP = "follow_up"

# Employee Schemas
class EmployeeBase(BaseModel):
    employee_id: str = Field(..., max_length=50)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    email: EmailStr
    department: str = Field(..., max_length=100)
    position: str = Field(..., max_length=100)
    hire_date: datetime
    manager_id: Optional[int] = None
    status: EmployeeStatus = EmployeeStatus.ACTIVE
    salary: Optional[float] = None

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    department: Optional[str] = None
    position: Optional[str] = None
    manager_id: Optional[int] = None
    status: Optional[EmployeeStatus] = None
    salary: Optional[float] = None

class Employee(EmployeeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Training Program Schemas
class TrainingProgramBase(BaseModel):
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    category: str = Field(..., max_length=100)
    duration_hours: float = Field(..., gt=0)
    cost_per_participant: float = Field(..., ge=0)
    max_participants: Optional[int] = None
    learning_objectives: Optional[str] = None
    status: TrainingStatus = TrainingStatus.DRAFT
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    instructor_name: Optional[str] = None

class TrainingProgramCreate(TrainingProgramBase):
    pass

class TrainingProgramUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    duration_hours: Optional[float] = None
    cost_per_participant: Optional[float] = None
    max_participants: Optional[int] = None
    learning_objectives: Optional[str] = None
    status: Optional[TrainingStatus] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    instructor_name: Optional[str] = None

class TrainingProgram(TrainingProgramBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Training Enrollment Schemas
class TrainingEnrollmentBase(BaseModel):
    employee_id: int
    training_program_id: int
    start_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    completion_status: str = "enrolled"
    attendance_percentage: float = Field(default=0.0, ge=0, le=100)
    satisfaction_score: Optional[float] = Field(None, ge=1, le=5)
    engagement_score: Optional[float] = Field(None, ge=1, le=10)
    time_spent_hours: float = Field(default=0.0, ge=0)

class TrainingEnrollmentCreate(TrainingEnrollmentBase):
    pass

class TrainingEnrollmentUpdate(BaseModel):
    start_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    completion_status: Optional[str] = None
    attendance_percentage: Optional[float] = None
    satisfaction_score: Optional[float] = None
    engagement_score: Optional[float] = None
    time_spent_hours: Optional[float] = None

class TrainingEnrollment(TrainingEnrollmentBase):
    id: int
    enrollment_date: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Assessment Schemas
class AssessmentBase(BaseModel):
    employee_id: int
    training_program_id: int
    assessment_type: AssessmentType
    score: float = Field(..., ge=0, le=100)
    max_score: float = Field(default=100.0, gt=0)
    assessment_date: datetime
    skills_assessed: Optional[str] = None
    notes: Optional[str] = None

class AssessmentCreate(AssessmentBase):
    pass

class AssessmentUpdate(BaseModel):
    score: Optional[float] = None
    max_score: Optional[float] = None
    assessment_date: Optional[datetime] = None
    skills_assessed: Optional[str] = None
    notes: Optional[str] = None

class Assessment(AssessmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Performance Metric Schemas
class PerformanceMetricBase(BaseModel):
    employee_id: int
    metric_name: str = Field(..., max_length=200)
    metric_value: float
    metric_unit: Optional[str] = None
    measurement_date: datetime
    period_start: Optional[datetime] = None
    period_end: Optional[datetime] = None
    target_value: Optional[float] = None
    notes: Optional[str] = None

class PerformanceMetricCreate(PerformanceMetricBase):
    pass

class PerformanceMetricUpdate(BaseModel):
    metric_value: Optional[float] = None
    metric_unit: Optional[str] = None
    measurement_date: Optional[datetime] = None
    period_start: Optional[datetime] = None
    period_end: Optional[datetime] = None
    target_value: Optional[float] = None
    notes: Optional[str] = None

class PerformanceMetric(PerformanceMetricBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# ROI Schemas
class TrainingROIBase(BaseModel):
    training_program_id: int
    total_cost: float = Field(..., ge=0)
    participant_count: int = Field(..., gt=0)
    productivity_improvement: Optional[float] = None
    revenue_impact: Optional[float] = None
    retention_impact: Optional[float] = None
    roi_percentage: Optional[float] = None
    calculation_period_months: int = Field(default=12, gt=0)
    notes: Optional[str] = None

class TrainingROICreate(TrainingROIBase):
    pass

class TrainingROI(TrainingROIBase):
    id: int
    calculation_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True

# Engagement Metric Schemas
class EngagementMetricBase(BaseModel):
    training_program_id: int
    total_enrolled: int = Field(default=0, ge=0)
    total_started: int = Field(default=0, ge=0)
    total_completed: int = Field(default=0, ge=0)
    total_dropped: int = Field(default=0, ge=0)
    average_completion_time_hours: Optional[float] = None
    average_satisfaction_score: Optional[float] = None
    average_engagement_score: Optional[float] = None
    completion_rate: Optional[float] = None
    dropout_rate: Optional[float] = None

class EngagementMetricCreate(EngagementMetricBase):
    pass

class EngagementMetric(EngagementMetricBase):
    id: int
    metric_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True

# Report Schemas
class TrainingEffectivenessReport(BaseModel):
    training_program_id: int
    training_program_name: str
    total_participants: int
    completion_rate: float
    average_satisfaction: float
    average_engagement: float
    pre_training_avg_score: float
    post_training_avg_score: float
    improvement_percentage: float
    roi_percentage: Optional[float] = None
    total_cost: float
    revenue_impact: Optional[float] = None

class PerformanceImprovementReport(BaseModel):
    employee_id: int
    employee_name: str
    training_programs: List[str]
    pre_training_performance: float
    post_training_performance: float
    improvement_percentage: float
    skills_improved: List[str]

class DashboardSummary(BaseModel):
    total_employees: int
    active_training_programs: int
    total_completions_this_month: int
    average_satisfaction_score: float
    total_training_investment: float
    estimated_roi: float
    top_performing_programs: List[str]
    engagement_trends: List[dict]