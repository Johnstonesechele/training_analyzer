#!/usr/bin/env python3
"""
Database initialization script for Training Effectiveness Analysis Tool
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import random

from app.core.database import engine, SessionLocal
from app.models.models import (
    Base, Employee, TrainingProgram, TrainingSession,
    PerformanceRecord, EngagementSurvey, ROICalculation, TrainingMetrics
)

def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully")

def seed_sample_data():
    """Seed the database with sample data"""
    print("Seeding sample data...")
    
    db = SessionLocal()
    
    try:
        # Create sample employees
        employees = [
            Employee(
                employee_id="EMP001",
                first_name="John",
                last_name="Smith",
                email="john.smith@company.com",
                department="Engineering",
                position="Senior Developer",
                hire_date=datetime.now() - timedelta(days=365)
            ),
            Employee(
                employee_id="EMP002",
                first_name="Sarah",
                last_name="Johnson",
                email="sarah.johnson@company.com",
                department="Sales",
                position="Sales Manager",
                hire_date=datetime.now() - timedelta(days=730)
            ),
            Employee(
                employee_id="EMP003",
                first_name="Michael",
                last_name="Brown",
                email="michael.brown@company.com",
                department="Marketing",
                position="Marketing Specialist",
                hire_date=datetime.now() - timedelta(days=180)
            ),
            Employee(
                employee_id="EMP004",
                first_name="Emily",
                last_name="Davis",
                email="emily.davis@company.com",
                department="HR",
                position="HR Coordinator",
                hire_date=datetime.now() - timedelta(days=90)
            ),
            Employee(
                employee_id="EMP005",
                first_name="David",
                last_name="Wilson",
                email="david.wilson@company.com",
                department="Engineering",
                position="Junior Developer",
                hire_date=datetime.now() - timedelta(days=60)
            )
        ]
        
        for employee in employees:
            db.add(employee)
        db.commit()
        print("✓ Sample employees created")
        
        # Create sample training programs
        training_programs = [
            TrainingProgram(
                name="Leadership Development",
                description="Comprehensive leadership training program",
                category="Leadership",
                duration_hours=40.0,
                cost_per_participant=2500.0
            ),
            TrainingProgram(
                name="Technical Skills Bootcamp",
                description="Advanced technical skills training",
                category="Technical",
                duration_hours=60.0,
                cost_per_participant=3000.0
            ),
            TrainingProgram(
                name="Sales Excellence",
                description="Sales techniques and customer relationship management",
                category="Sales",
                duration_hours=30.0,
                cost_per_participant=1500.0
            ),
            TrainingProgram(
                name="Communication Skills",
                description="Effective communication and presentation skills",
                category="Soft Skills",
                duration_hours=20.0,
                cost_per_participant=800.0
            )
        ]
        
        for program in training_programs:
            db.add(program)
        db.commit()
        print("✓ Sample training programs created")
        
        # Create sample performance records
        for employee in employees:
            for i in range(6):  # 6 months of performance data
                date = datetime.now() - timedelta(days=30 * i)
                performance_record = PerformanceRecord(
                    employee_id=employee.id,
                    period_start=date - timedelta(days=30),
                    period_end=date,
                    productivity_score=random.uniform(70, 95),
                    quality_score=random.uniform(75, 98),
                    efficiency_score=random.uniform(65, 90),
                    teamwork_score=random.uniform(80, 95),
                    overall_score=random.uniform(75, 92),
                    notes=f"Performance assessment for {date.strftime('%B %Y')}"
                )
                db.add(performance_record)
        
        db.commit()
        print("✓ Sample performance records created")
        
        # Create sample engagement surveys
        for employee in employees:
            for i in range(4):  # 4 quarterly surveys
                date = datetime.now() - timedelta(days=90 * i)
                engagement_survey = EngagementSurvey(
                    employee_id=employee.id,
                    survey_date=date,
                    job_satisfaction=random.randint(6, 10),
                    training_satisfaction=random.randint(7, 10),
                    career_growth_satisfaction=random.randint(6, 9),
                    work_life_balance=random.randint(5, 9),
                    team_collaboration=random.randint(7, 10),
                    overall_engagement=random.randint(6, 9),
                    comments=f"Quarterly engagement survey - {date.strftime('%B %Y')}"
                )
                db.add(engagement_survey)
        
        db.commit()
        print("✓ Sample engagement surveys created")
        
        # Create sample ROI calculations
        for program in training_programs:
            total_cost = program.cost_per_participant * random.randint(10, 25)
            total_benefits = total_cost * random.uniform(1.2, 2.5)  # 20-150% ROI
            roi_percentage = ((total_benefits - total_cost) / total_cost) * 100
            payback_period = total_cost / (total_benefits / 12) if total_benefits > 0 else 0
            npv = total_benefits / 1.1 - total_cost  # 10% discount rate
            
            roi_calculation = ROICalculation(
                training_program_id=program.id,
                total_cost=total_cost,
                total_benefits=total_benefits,
                roi_percentage=roi_percentage,
                payback_period_months=payback_period,
                net_present_value=npv,
                assumptions="Sample ROI calculation with 10% discount rate"
            )
            db.add(roi_calculation)
        
        db.commit()
        print("✓ Sample ROI calculations created")
        
        # Create sample training metrics
        for program in training_programs:
            training_metrics = TrainingMetrics(
                training_program_id=program.id,
                completion_rate=random.uniform(75, 95),
                average_score=random.uniform(80, 95),
                satisfaction_rating=random.uniform(7, 9.5),
                knowledge_retention_rate=random.uniform(70, 90),
                skill_improvement_rate=random.uniform(60, 85),
                participant_count=random.randint(15, 30)
            )
            db.add(training_metrics)
        
        db.commit()
        print("✓ Sample training metrics created")
        
        print("\n🎉 Database initialization completed successfully!")
        print(f"Created {len(employees)} employees")
        print(f"Created {len(training_programs)} training programs")
        print("Sample data is ready for testing the application")
        
    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def main():
    """Main initialization function"""
    print("🚀 Initializing Training Effectiveness Analysis Tool Database")
    print("=" * 60)
    
    try:
        create_tables()
        seed_sample_data()
        
        print("\n✅ Database setup completed successfully!")
        print("\nNext steps:")
        print("1. Start the application: python main.py")
        print("2. Access the API documentation: http://localhost:8000/docs")
        print("3. Access the dashboard: http://localhost:8000/dashboard")
        
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()