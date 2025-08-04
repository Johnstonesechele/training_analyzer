#!/usr/bin/env python3
"""
Database initialization script for Training Effectiveness Analysis Tool
"""

import sys
import os
from datetime import datetime, timedelta
import random

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.models.database import engine, Base, SessionLocal
from app.models import Employee, TrainingProgram, Performance, Engagement, ROIMetrics
from app.models.training_program import TrainingType, TrainingStatus
from app.models.performance import PerformanceType
from app.models.engagement import EngagementType
from app.models.roi_metrics import ROIType


def create_sample_data():
    """Create sample data for demonstration"""
    db = SessionLocal()
    
    try:
        # Create sample employees
        employees = []
        departments = ["Engineering", "Sales", "Marketing", "HR", "Finance"]
        positions = ["Software Engineer", "Sales Representative", "Marketing Specialist", "HR Manager", "Financial Analyst"]
        
        for i in range(50):
            employee = Employee(
                employee_id=f"EMP{i+1:03d}",
                first_name=f"Employee{i+1}",
                last_name=f"Smith{i+1}",
                email=f"employee{i+1}@company.com",
                department=random.choice(departments),
                position=random.choice(positions),
                hire_date=datetime.now() - timedelta(days=random.randint(30, 1000)),
                salary=random.randint(50000, 120000),
                location="New York",
                is_active=True
            )
            employees.append(employee)
            db.add(employee)
        
        # Create sample training programs
        training_programs = []
        program_names = [
            "Advanced Python Development",
            "Sales Techniques Mastery",
            "Digital Marketing Fundamentals",
            "Leadership Skills Workshop",
            "Data Analysis with Excel",
            "Customer Service Excellence",
            "Project Management Basics",
            "Communication Skills",
            "Time Management",
            "Team Building Workshop"
        ]
        
        for i, name in enumerate(program_names):
            program = TrainingProgram(
                name=name,
                description=f"Comprehensive training program for {name.lower()}",
                training_type=random.choice(list(TrainingType)),
                status=random.choice([TrainingStatus.COMPLETED, TrainingStatus.IN_PROGRESS]),
                start_date=datetime.now() - timedelta(days=random.randint(30, 180)),
                end_date=datetime.now() + timedelta(days=random.randint(30, 90)),
                duration_hours=random.randint(8, 40),
                cost_per_participant=random.randint(500, 2000),
                max_participants=random.randint(10, 30),
                instructor=f"Instructor {i+1}",
                location="Training Center",
                objectives=f"Learn {name.lower()} skills and techniques",
                materials_provided=True,
                certification_offered=random.choice([True, False])
            )
            training_programs.append(program)
            db.add(program)
        
        db.commit()
        
        # Create sample performance records
        for employee in employees[:30]:  # First 30 employees
            for program in training_programs[:5]:  # First 5 programs
                # Pre-training performance
                pre_performance = Performance(
                    employee_id=employee.id,
                    training_program_id=program.id,
                    performance_type=PerformanceType.PRE_TRAINING,
                    assessment_date=program.start_date - timedelta(days=7),
                    skill_score=random.randint(60, 85),
                    productivity_score=random.randint(65, 80),
                    quality_score=random.randint(70, 85),
                    efficiency_score=random.randint(60, 80),
                    overall_score=random.randint(65, 82),
                    tasks_completed=random.randint(8, 15),
                    errors_made=random.randint(1, 5),
                    time_to_complete=random.uniform(2.0, 4.0),
                    customer_satisfaction=random.uniform(3.5, 4.2)
                )
                db.add(pre_performance)
                
                # Post-training performance
                post_performance = Performance(
                    employee_id=employee.id,
                    training_program_id=program.id,
                    performance_type=PerformanceType.POST_TRAINING,
                    assessment_date=program.end_date + timedelta(days=7),
                    skill_score=random.randint(80, 95),
                    productivity_score=random.randint(80, 95),
                    quality_score=random.randint(85, 95),
                    efficiency_score=random.randint(80, 90),
                    overall_score=random.randint(82, 95),
                    tasks_completed=random.randint(12, 20),
                    errors_made=random.randint(0, 3),
                    time_to_complete=random.uniform(1.5, 3.0),
                    customer_satisfaction=random.uniform(4.0, 4.8)
                )
                db.add(post_performance)
        
        # Create sample engagement records
        for employee in employees[:30]:
            for program in training_programs[:5]:
                engagement = Engagement(
                    employee_id=employee.id,
                    training_program_id=program.id,
                    engagement_type=random.choice(list(EngagementType)),
                    assessment_date=program.end_date,
                    participation_rate=random.randint(75, 95),
                    attendance_rate=random.randint(80, 98),
                    completion_rate=random.randint(85, 100),
                    interaction_score=random.randint(70, 95),
                    satisfaction_score=random.uniform(3.5, 5.0),
                    time_spent_training=random.uniform(20.0, 50.0),
                    sessions_attended=random.randint(8, 12),
                    total_sessions=12,
                    questions_asked=random.randint(2, 8),
                    assignments_completed=random.randint(8, 12),
                    group_activities_participated=random.randint(3, 6),
                    instructor_rating=random.uniform(3.5, 5.0),
                    material_rating=random.uniform(3.5, 5.0),
                    overall_experience_rating=random.uniform(3.5, 5.0),
                    would_recommend=random.choice([True, False]),
                    found_valuable=random.choice([True, False]),
                    needs_improvement=random.choice([True, False])
                )
                db.add(engagement)
        
        # Create sample ROI metrics
        for program in training_programs[:8]:
            roi_metric = ROIMetrics(
                training_program_id=program.id,
                roi_type=random.choice(list(ROIType)),
                assessment_date=program.end_date + timedelta(days=30),
                total_training_cost=program.cost_per_participant * random.randint(10, 25),
                cost_per_participant=program.cost_per_participant,
                instructor_cost=random.randint(2000, 8000),
                material_cost=random.randint(500, 2000),
                facility_cost=random.randint(1000, 5000),
                technology_cost=random.randint(500, 1500),
                pre_training_performance=random.randint(65, 82),
                post_training_performance=random.randint(82, 95),
                performance_improvement=random.randint(10, 25),
                skill_improvement_rate=random.randint(15, 30),
                productivity_gain=random.randint(15, 35),
                time_saved=random.uniform(5.0, 15.0),
                efficiency_improvement=random.randint(10, 25),
                quality_improvement=random.randint(10, 20),
                revenue_impact=random.randint(50000, 200000),
                cost_savings=random.randint(10000, 50000),
                roi_percentage=random.randint(120, 300),
                payback_period=random.uniform(3.0, 12.0),
                retention_rate_before=random.randint(70, 85),
                retention_rate_after=random.randint(85, 95),
                turnover_reduction=random.randint(5, 15),
                employee_satisfaction_improvement=random.randint(10, 25),
                customer_satisfaction_improvement=random.randint(10, 20),
                error_reduction=random.randint(15, 30),
                compliance_improvement=random.randint(10, 25),
                innovation_impact=random.randint(5, 20),
                time_to_competency=random.uniform(30.0, 60.0),
                certification_rate=random.randint(75, 95),
                knowledge_retention=random.randint(80, 95)
            )
            db.add(roi_metric)
        
        db.commit()
        print("✅ Sample data created successfully!")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()


def init_database():
    """Initialize the database"""
    try:
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully!")
        
        # Create sample data
        create_sample_data()
        
        print("✅ Database initialization completed!")
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")


if __name__ == "__main__":
    print("🚀 Initializing Training Effectiveness Analysis Tool Database...")
    init_database()