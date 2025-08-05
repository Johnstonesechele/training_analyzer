from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime


class ROIAnalysis(BaseModel):
    total_investment: float
    total_return: float
    roi_percentage: float
    payback_period_months: float
    cost_per_participant: float
    revenue_per_participant: float
    training_programs_analyzed: int
    participants_count: int
    average_performance_improvement: float
    average_productivity_gain: float
    retention_improvement: float
    customer_satisfaction_improvement: float


class PerformanceAnalysis(BaseModel):
    average_pre_training_score: float
    average_post_training_score: float
    average_improvement: float
    skill_improvement_rate: float
    productivity_gain_percentage: float
    quality_improvement_percentage: float
    efficiency_improvement_percentage: float
    time_to_competency_days: float
    certification_rate: float
    knowledge_retention_rate: float
    performance_trends: List[Dict[str, Any]]
    department_performance: Dict[str, float]
    training_type_effectiveness: Dict[str, float]


class EngagementAnalysis(BaseModel):
    average_participation_rate: float
    average_attendance_rate: float
    average_completion_rate: float
    average_satisfaction_score: float
    average_interaction_score: float
    time_spent_training_hours: float
    questions_per_participant: float
    assignments_completion_rate: float
    group_activity_participation_rate: float
    would_recommend_percentage: float
    found_valuable_percentage: float
    engagement_trends: List[Dict[str, Any]]
    department_engagement: Dict[str, float]
    training_type_engagement: Dict[str, float]


class AnalyticsResponse(BaseModel):
    roi_analysis: ROIAnalysis
    performance_analysis: PerformanceAnalysis
    engagement_analysis: EngagementAnalysis
    generated_at: datetime
    date_range: Dict[str, datetime]
    total_employees: int
    total_training_programs: int
    total_assessments: int