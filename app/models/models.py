from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from datetime import datetime

class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String, unique=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    department = Column(String, nullable=False)
    position = Column(String, nullable=False)
    hire_date = Column(DateTime, default=datetime.utcnow)
    manager_id = Column(Integer, ForeignKey("employees.id"), nullable=True)
    
    # Relationships
    performance_records = relationship("PerformanceRecord", back_populates="employee")
    training_enrollments = relationship("TrainingEnrollment", back_populates="employee")
    engagement_surveys = relationship("EngagementSurvey", back_populates="employee")

class TrainingProgram(Base):
    __tablename__ = "training_programs"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String, nullable=False)
    duration_hours = Column(Float, nullable=False)
    cost_per_participant = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    enrollments = relationship("TrainingEnrollment", back_populates="training_program")
    sessions = relationship("TrainingSession", back_populates="training_program")

class TrainingSession(Base):
    __tablename__ = "training_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"))
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    instructor = Column(String, nullable=False)
    location = Column(String)
    max_participants = Column(Integer)
    actual_participants = Column(Integer, default=0)
    
    # Relationships
    training_program = relationship("TrainingProgram", back_populates="sessions")
    enrollments = relationship("TrainingEnrollment", back_populates="training_session")

class TrainingEnrollment(Base):
    __tablename__ = "training_enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    training_program_id = Column(Integer, ForeignKey("training_programs.id"))
    training_session_id = Column(Integer, ForeignKey("training_sessions.id"))
    enrollment_date = Column(DateTime, default=datetime.utcnow)
    completion_date = Column(DateTime, nullable=True)
    completion_score = Column(Float, nullable=True)
    certificate_issued = Column(Boolean, default=False)
    status = Column(String, default="enrolled")  # enrolled, completed, dropped
    
    # Relationships
    employee = relationship("Employee", back_populates="training_enrollments")
    training_program = relationship("TrainingProgram", back_populates="enrollments")
    training_session = relationship("TrainingSession", back_populates="enrollments")

class PerformanceRecord(Base):
    __tablename__ = "performance_records"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    period_start = Column(DateTime, nullable=False)
    period_end = Column(DateTime, nullable=False)
    productivity_score = Column(Float, nullable=False)
    quality_score = Column(Float, nullable=False)
    efficiency_score = Column(Float, nullable=False)
    teamwork_score = Column(Float, nullable=False)
    overall_score = Column(Float, nullable=False)
    notes = Column(Text)
    recorded_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    employee = relationship("Employee", back_populates="performance_records")

class EngagementSurvey(Base):
    __tablename__ = "engagement_surveys"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    survey_date = Column(DateTime, default=datetime.utcnow)
    job_satisfaction = Column(Integer, nullable=False)  # 1-10 scale
    training_satisfaction = Column(Integer, nullable=False)  # 1-10 scale
    career_growth_satisfaction = Column(Integer, nullable=False)  # 1-10 scale
    work_life_balance = Column(Integer, nullable=False)  # 1-10 scale
    team_collaboration = Column(Integer, nullable=False)  # 1-10 scale
    overall_engagement = Column(Integer, nullable=False)  # 1-10 scale
    comments = Column(Text)
    
    # Relationships
    employee = relationship("Employee", back_populates="engagement_surveys")

class ROICalculation(Base):
    __tablename__ = "roi_calculations"
    
    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"))
    calculation_date = Column(DateTime, default=datetime.utcnow)
    total_cost = Column(Float, nullable=False)
    total_benefits = Column(Float, nullable=False)
    roi_percentage = Column(Float, nullable=False)
    payback_period_months = Column(Float, nullable=False)
    net_present_value = Column(Float, nullable=False)
    assumptions = Column(Text)
    
    # Relationships
    training_program = relationship("TrainingProgram")

class TrainingMetrics(Base):
    __tablename__ = "training_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"))
    metric_date = Column(DateTime, default=datetime.utcnow)
    completion_rate = Column(Float, nullable=False)
    average_score = Column(Float, nullable=False)
    satisfaction_rating = Column(Float, nullable=False)
    knowledge_retention_rate = Column(Float, nullable=False)
    skill_improvement_rate = Column(Float, nullable=False)
    participant_count = Column(Integer, nullable=False)
    
    # Relationships
    training_program = relationship("TrainingProgram")