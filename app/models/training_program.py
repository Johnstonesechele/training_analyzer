from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from .database import Base


class TrainingType(enum.Enum):
    ONLINE = "online"
    IN_PERSON = "in_person"
    HYBRID = "hybrid"
    WORKSHOP = "workshop"
    CERTIFICATION = "certification"


class TrainingStatus(enum.Enum):
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TrainingProgram(Base):
    __tablename__ = "training_programs"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    training_type = Column(Enum(TrainingType), nullable=False)
    status = Column(Enum(TrainingStatus), default=TrainingStatus.PLANNED)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    duration_hours = Column(Float, nullable=False)
    cost_per_participant = Column(Float, nullable=True)
    max_participants = Column(Integer, nullable=True)
    instructor = Column(String, nullable=True)
    location = Column(String, nullable=True)
    objectives = Column(Text, nullable=True)
    prerequisites = Column(Text, nullable=True)
    materials_provided = Column(Boolean, default=True)
    certification_offered = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationships
    performances = relationship("Performance", back_populates="training_program")
    engagements = relationship("Engagement", back_populates="training_program")
    roi_metrics = relationship("ROIMetrics", back_populates="training_program")
    
    def __repr__(self):
        return f"<TrainingProgram(id={self.id}, name='{self.name}')>"