from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class EmployeeStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    TERMINATED = "terminated"

class TrainingStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class AssessmentType(str, enum.Enum):
    PRE_TRAINING = "pre_training"
    POST_TRAINING = "post_training"
    FOLLOW_UP = "follow_up"

class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String(50), unique=True, index=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    department = Column(String(100), nullable=False)
    position = Column(String(100), nullable=False)
    hire_date = Column(DateTime, nullable=False)
    manager_id = Column(Integer, ForeignKey("employees.id"), nullable=True)
    status = Column(Enum(EmployeeStatus), default=EmployeeStatus.ACTIVE)
    salary = Column(Float, nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    manager = relationship("Employee", remote_side=[id])
    training_enrollments = relationship("TrainingEnrollment", back_populates="employee")
    assessments = relationship("Assessment", back_populates="employee")
    performance_metrics = relationship("PerformanceMetric", back_populates="employee")

class TrainingProgram(Base):
    __tablename__ = "training_programs"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=False)
    duration_hours = Column(Float, nullable=False)
    cost_per_participant = Column(Float, nullable=False)
    max_participants = Column(Integer, nullable=True)
    learning_objectives = Column(Text, nullable=True)
    status = Column(Enum(TrainingStatus), default=TrainingStatus.DRAFT)
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)
    instructor_name = Column(String(200), nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    enrollments = relationship("TrainingEnrollment", back_populates="training_program")
    assessments = relationship("Assessment", back_populates="training_program")

class TrainingEnrollment(Base):
    __tablename__ = "training_enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    enrollment_date = Column(DateTime, default=func.now())
    start_date = Column(DateTime, nullable=True)
    completion_date = Column(DateTime, nullable=True)
    completion_status = Column(String(50), default="enrolled")  # enrolled, in_progress, completed, dropped
    attendance_percentage = Column(Float, default=0.0)
    satisfaction_score = Column(Float, nullable=True)  # 1-5 scale
    engagement_score = Column(Float, nullable=True)  # 1-10 scale
    time_spent_hours = Column(Float, default=0.0)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    employee = relationship("Employee", back_populates="training_enrollments")
    training_program = relationship("TrainingProgram", back_populates="enrollments")

class Assessment(Base):
    __tablename__ = "assessments"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    assessment_type = Column(Enum(AssessmentType), nullable=False)
    score = Column(Float, nullable=False)  # 0-100 scale
    max_score = Column(Float, default=100.0)
    assessment_date = Column(DateTime, default=func.now())
    skills_assessed = Column(Text, nullable=True)  # JSON string of skills and scores
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now())
    
    # Relationships
    employee = relationship("Employee", back_populates="assessments")
    training_program = relationship("TrainingProgram", back_populates="assessments")

class PerformanceMetric(Base):
    __tablename__ = "performance_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    metric_name = Column(String(200), nullable=False)
    metric_value = Column(Float, nullable=False)
    metric_unit = Column(String(50), nullable=True)
    measurement_date = Column(DateTime, nullable=False)
    period_start = Column(DateTime, nullable=True)
    period_end = Column(DateTime, nullable=True)
    target_value = Column(Float, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now())
    
    # Relationships
    employee = relationship("Employee", back_populates="performance_metrics")

class TrainingROI(Base):
    __tablename__ = "training_roi"
    
    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    total_cost = Column(Float, nullable=False)
    participant_count = Column(Integer, nullable=False)
    productivity_improvement = Column(Float, nullable=True)  # Percentage
    revenue_impact = Column(Float, nullable=True)  # Dollar amount
    retention_impact = Column(Float, nullable=True)  # Percentage
    roi_percentage = Column(Float, nullable=True)
    calculation_date = Column(DateTime, default=func.now())
    calculation_period_months = Column(Integer, default=12)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now())
    
    # Relationships
    training_program = relationship("TrainingProgram")

class EngagementMetric(Base):
    __tablename__ = "engagement_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    metric_date = Column(DateTime, default=func.now())
    total_enrolled = Column(Integer, default=0)
    total_started = Column(Integer, default=0)
    total_completed = Column(Integer, default=0)
    total_dropped = Column(Integer, default=0)
    average_completion_time_hours = Column(Float, nullable=True)
    average_satisfaction_score = Column(Float, nullable=True)
    average_engagement_score = Column(Float, nullable=True)
    completion_rate = Column(Float, nullable=True)  # Percentage
    dropout_rate = Column(Float, nullable=True)  # Percentage
    created_at = Column(DateTime, default=func.now())
    
    # Relationships
    training_program = relationship("TrainingProgram")