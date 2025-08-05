from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey, Boolean, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from .database import Base


class ROIType(enum.Enum):
    COST_ANALYSIS = "cost_analysis"
    PERFORMANCE_GAIN = "performance_gain"
    PRODUCTIVITY_IMPROVEMENT = "productivity_improvement"
    RETENTION_IMPACT = "retention_impact"
    BUSINESS_IMPACT = "business_impact"


class ROIMetrics(Base):
    __tablename__ = "roi_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    roi_type = Column(Enum(ROIType), nullable=False)
    assessment_date = Column(DateTime, nullable=False)
    
    # Cost metrics
    total_training_cost = Column(Float, nullable=True)
    cost_per_participant = Column(Float, nullable=True)
    instructor_cost = Column(Float, nullable=True)
    material_cost = Column(Float, nullable=True)
    facility_cost = Column(Float, nullable=True)
    technology_cost = Column(Float, nullable=True)
    
    # Performance gain metrics
    pre_training_performance = Column(Float, nullable=True)
    post_training_performance = Column(Float, nullable=True)
    performance_improvement = Column(Float, nullable=True)
    skill_improvement_rate = Column(Float, nullable=True)
    
    # Productivity metrics
    productivity_gain = Column(Float, nullable=True)  # percentage
    time_saved = Column(Float, nullable=True)  # hours
    efficiency_improvement = Column(Float, nullable=True)  # percentage
    quality_improvement = Column(Float, nullable=True)  # percentage
    
    # Financial impact
    revenue_impact = Column(Float, nullable=True)
    cost_savings = Column(Float, nullable=True)
    roi_percentage = Column(Float, nullable=True)
    payback_period = Column(Float, nullable=True)  # months
    
    # Retention metrics
    retention_rate_before = Column(Float, nullable=True)
    retention_rate_after = Column(Float, nullable=True)
    turnover_reduction = Column(Float, nullable=True)
    employee_satisfaction_improvement = Column(Float, nullable=True)
    
    # Business impact
    customer_satisfaction_improvement = Column(Float, nullable=True)
    error_reduction = Column(Float, nullable=True)
    compliance_improvement = Column(Float, nullable=True)
    innovation_impact = Column(Float, nullable=True)
    
    # Additional metrics
    time_to_competency = Column(Float, nullable=True)  # days
    certification_rate = Column(Float, nullable=True)  # percentage
    knowledge_retention = Column(Float, nullable=True)  # percentage
    
    # Qualitative assessment
    business_impact_description = Column(Text, nullable=True)
    challenges_faced = Column(Text, nullable=True)
    recommendations = Column(Text, nullable=True)
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    training_program = relationship("TrainingProgram", back_populates="roi_metrics")
    
    def __repr__(self):
        return f"<ROIMetrics(id={self.id}, training_program_id={self.training_program_id}, type={self.roi_type})>"