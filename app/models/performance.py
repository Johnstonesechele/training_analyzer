from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from .database import Base


class PerformanceType(enum.Enum):
    PRE_TRAINING = "pre_training"
    POST_TRAINING = "post_training"
    ONGOING = "ongoing"


class Performance(Base):
    __tablename__ = "performances"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=True)
    performance_type = Column(Enum(PerformanceType), nullable=False)
    assessment_date = Column(DateTime, nullable=False)
    
    # Performance metrics
    skill_score = Column(Float, nullable=True)  # 0-100
    productivity_score = Column(Float, nullable=True)  # 0-100
    quality_score = Column(Float, nullable=True)  # 0-100
    efficiency_score = Column(Float, nullable=True)  # 0-100
    overall_score = Column(Float, nullable=True)  # 0-100
    
    # Additional metrics
    tasks_completed = Column(Integer, nullable=True)
    errors_made = Column(Integer, nullable=True)
    time_to_complete = Column(Float, nullable=True)  # in hours
    customer_satisfaction = Column(Float, nullable=True)  # 1-5 scale
    
    # Qualitative feedback
    supervisor_feedback = Column(Text, nullable=True)
    self_assessment = Column(Text, nullable=True)
    improvement_areas = Column(Text, nullable=True)
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    employee = relationship("Employee", back_populates="performances")
    training_program = relationship("TrainingProgram", back_populates="performances")
    
    def __repr__(self):
        return f"<Performance(id={self.id}, employee_id={self.employee_id}, type={self.performance_type})>"