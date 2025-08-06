from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.roi_metrics import ROIType


class ROIMetricsBase(BaseModel):
    training_program_id: int
    roi_type: ROIType
    assessment_date: datetime
    total_training_cost: Optional[float] = None
    cost_per_participant: Optional[float] = None
    instructor_cost: Optional[float] = None
    material_cost: Optional[float] = None
    facility_cost: Optional[float] = None
    technology_cost: Optional[float] = None
    pre_training_performance: Optional[float] = None
    post_training_performance: Optional[float] = None
    performance_improvement: Optional[float] = None
    skill_improvement_rate: Optional[float] = None
    productivity_gain: Optional[float] = None
    time_saved: Optional[float] = None
    efficiency_improvement: Optional[float] = None
    quality_improvement: Optional[float] = None
    revenue_impact: Optional[float] = None
    cost_savings: Optional[float] = None
    roi_percentage: Optional[float] = None
    payback_period: Optional[float] = None
    retention_rate_before: Optional[float] = None
    retention_rate_after: Optional[float] = None
    turnover_reduction: Optional[float] = None
    employee_satisfaction_improvement: Optional[float] = None
    customer_satisfaction_improvement: Optional[float] = None
    error_reduction: Optional[float] = None
    compliance_improvement: Optional[float] = None
    innovation_impact: Optional[float] = None
    time_to_competency: Optional[float] = None
    certification_rate: Optional[float] = None
    knowledge_retention: Optional[float] = None
    business_impact_description: Optional[str] = None
    challenges_faced: Optional[str] = None
    recommendations: Optional[str] = None


class ROIMetricsCreate(ROIMetricsBase):
    pass


class ROIMetricsUpdate(BaseModel):
    roi_type: Optional[ROIType] = None
    assessment_date: Optional[datetime] = None
    total_training_cost: Optional[float] = None
    cost_per_participant: Optional[float] = None
    instructor_cost: Optional[float] = None
    material_cost: Optional[float] = None
    facility_cost: Optional[float] = None
    technology_cost: Optional[float] = None
    pre_training_performance: Optional[float] = None
    post_training_performance: Optional[float] = None
    performance_improvement: Optional[float] = None
    skill_improvement_rate: Optional[float] = None
    productivity_gain: Optional[float] = None
    time_saved: Optional[float] = None
    efficiency_improvement: Optional[float] = None
    quality_improvement: Optional[float] = None
    revenue_impact: Optional[float] = None
    cost_savings: Optional[float] = None
    roi_percentage: Optional[float] = None
    payback_period: Optional[float] = None
    retention_rate_before: Optional[float] = None
    retention_rate_after: Optional[float] = None
    turnover_reduction: Optional[float] = None
    employee_satisfaction_improvement: Optional[float] = None
    customer_satisfaction_improvement: Optional[float] = None
    error_reduction: Optional[float] = None
    compliance_improvement: Optional[float] = None
    innovation_impact: Optional[float] = None
    time_to_competency: Optional[float] = None
    certification_rate: Optional[float] = None
    knowledge_retention: Optional[float] = None
    business_impact_description: Optional[str] = None
    challenges_faced: Optional[str] = None
    recommendations: Optional[str] = None


class ROIMetricsResponse(ROIMetricsBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True