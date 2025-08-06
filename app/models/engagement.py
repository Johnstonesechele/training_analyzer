from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey, Boolean, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from .database import Base


class EngagementType(enum.Enum):
    PARTICIPATION = "participation"
    FEEDBACK = "feedback"
    INTERACTION = "interaction"
    COMPLETION = "completion"


class Engagement(Base):
    __tablename__ = "engagements"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    engagement_type = Column(Enum(EngagementType), nullable=False)
    assessment_date = Column(DateTime, nullable=False)
    
    # Engagement metrics
    participation_rate = Column(Float, nullable=True)  # 0-100
    attendance_rate = Column(Float, nullable=True)  # 0-100
    completion_rate = Column(Float, nullable=True)  # 0-100
    interaction_score = Column(Float, nullable=True)  # 0-100
    satisfaction_score = Column(Float, nullable=True)  # 1-5 scale
    
    # Time-based metrics
    time_spent_training = Column(Float, nullable=True)  # in hours
    sessions_attended = Column(Integer, nullable=True)
    total_sessions = Column(Integer, nullable=True)
    
    # Behavioral metrics
    questions_asked = Column(Integer, nullable=True)
    assignments_completed = Column(Integer, nullable=True)
    group_activities_participated = Column(Integer, nullable=True)
    
    # Feedback
    training_feedback = Column(Text, nullable=True)
    instructor_rating = Column(Float, nullable=True)  # 1-5 scale
    material_rating = Column(Float, nullable=True)  # 1-5 scale
    overall_experience_rating = Column(Float, nullable=True)  # 1-5 scale
    
    # Additional flags
    would_recommend = Column(Boolean, nullable=True)
    found_valuable = Column(Boolean, nullable=True)
    needs_improvement = Column(Boolean, nullable=True)
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    employee = relationship("Employee", back_populates="engagements")
    training_program = relationship("TrainingProgram", back_populates="engagements")
    
    def __repr__(self):
        return f"<Engagement(id={self.id}, employee_id={self.employee_id}, type={self.engagement_type})>"