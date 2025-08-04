import random
import sys
import os
from datetime import datetime, timedelta
from faker import Faker

# Add the parent directory to the path to import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, init_db
from app.models.database_models import (
    Employee, TrainingProgram, TrainingEnrollment, Assessment, 
    PerformanceMetric, TrainingROI, EngagementMetric,
    EmployeeStatus, TrainingStatus, AssessmentType
)

fake = Faker()
Faker.seed(42)  # For reproducible data
random.seed(42)

class SampleDataGenerator:
    def __init__(self):
        self.db = SessionLocal()
        
    def __enter__(self):
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.db.close()
    
    def generate_all_data(self):
        """Generate complete sample dataset"""
        print("🚀 Starting sample data generation...")
        
        # Initialize database
        init_db()
        
        # Clear existing data
        self.clear_existing_data()
        
        # Generate data in order of dependencies
        employees = self.generate_employees(100)
        print(f"✅ Generated {len(employees)} employees")
        
        training_programs = self.generate_training_programs(20)
        print(f"✅ Generated {len(training_programs)} training programs")
        
        enrollments = self.generate_training_enrollments(employees, training_programs, 300)
        print(f"✅ Generated {len(enrollments)} training enrollments")
        
        assessments = self.generate_assessments(enrollments, 400)
        print(f"✅ Generated {len(assessments)} assessments")
        
        performance_metrics = self.generate_performance_metrics(employees, 500)
        print(f"✅ Generated {len(performance_metrics)} performance metrics")
        
        roi_records = self.generate_roi_records(training_programs, 15)
        print(f"✅ Generated {len(roi_records)} ROI records")
        
        engagement_metrics = self.generate_engagement_metrics(training_programs, 50)
        print(f"✅ Generated {len(engagement_metrics)} engagement metrics")
        
        print("🎉 Sample data generation completed successfully!")
        
        # Print summary statistics
        self.print_summary_statistics()
    
    def clear_existing_data(self):
        """Clear existing data from all tables"""
        print("🧹 Clearing existing data...")
        
        # Delete in reverse order of dependencies
        self.db.query(EngagementMetric).delete()
        self.db.query(TrainingROI).delete()
        self.db.query(PerformanceMetric).delete()
        self.db.query(Assessment).delete()
        self.db.query(TrainingEnrollment).delete()
        self.db.query(TrainingProgram).delete()
        self.db.query(Employee).delete()
        
        self.db.commit()
    
    def generate_employees(self, count):
        """Generate sample employees"""
        departments = [
            "Engineering", "Sales", "Marketing", "Human Resources", 
            "Finance", "Operations", "Customer Support", "Product Management"
        ]
        
        positions = {
            "Engineering": ["Software Engineer", "Senior Developer", "Tech Lead", "Engineering Manager"],
            "Sales": ["Sales Representative", "Account Manager", "Sales Director", "VP Sales"],
            "Marketing": ["Marketing Specialist", "Content Manager", "Marketing Director", "CMO"],
            "Human Resources": ["HR Generalist", "Recruiter", "HR Manager", "CHRO"],
            "Finance": ["Financial Analyst", "Accountant", "Finance Manager", "CFO"],
            "Operations": ["Operations Specialist", "Process Manager", "Operations Director", "COO"],
            "Customer Support": ["Support Agent", "Support Manager", "Customer Success Manager"],
            "Product Management": ["Product Manager", "Senior PM", "Product Director", "VP Product"]
        }
        
        employees = []
        
        for i in range(count):
            department = random.choice(departments)
            position = random.choice(positions[department])
            
            employee = Employee(
                employee_id=f"EMP{i+1:04d}",
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                email=fake.email(),
                department=department,
                position=position,
                hire_date=fake.date_between(start_date='-5y', end_date='today'),
                manager_id=None,  # We'll set some managers later
                status=random.choice([EmployeeStatus.ACTIVE] * 9 + [EmployeeStatus.INACTIVE]),
                salary=random.randint(40000, 200000),
                created_at=fake.date_time_between(start_date='-2y', end_date='now'),
                updated_at=fake.date_time_between(start_date='-1y', end_date='now')
            )
            
            employees.append(employee)
            self.db.add(employee)
        
        self.db.commit()
        
        # Set some managers (about 20% of employees are managers)
        managers = random.sample(employees, count // 5)
        for employee in employees:
            if employee not in managers and random.random() < 0.8:
                # Find a manager in the same department
                dept_managers = [m for m in managers if m.department == employee.department]
                if dept_managers:
                    employee.manager_id = random.choice(dept_managers).id
        
        self.db.commit()
        return employees
    
    def generate_training_programs(self, count):
        """Generate sample training programs"""
        categories = [
            "Technical Skills", "Leadership", "Communication", "Safety", 
            "Compliance", "Soft Skills", "Product Training", "Sales Training"
        ]
        
        program_names = {
            "Technical Skills": [
                "Python Programming Fundamentals", "Advanced JavaScript", "Database Design",
                "Cloud Computing Basics", "Cybersecurity Awareness", "API Development"
            ],
            "Leadership": [
                "Management Essentials", "Strategic Leadership", "Team Building",
                "Conflict Resolution", "Performance Management", "Executive Coaching"
            ],
            "Communication": [
                "Effective Presentation Skills", "Written Communication", "Cross-Cultural Communication",
                "Active Listening", "Public Speaking", "Email Etiquette"
            ],
            "Safety": [
                "Workplace Safety", "Emergency Procedures", "Ergonomics Training",
                "Chemical Safety", "Fire Safety", "First Aid Certification"
            ],
            "Compliance": [
                "GDPR Compliance", "Financial Regulations", "HR Compliance",
                "Anti-Harassment Training", "Code of Conduct", "Data Privacy"
            ],
            "Soft Skills": [
                "Time Management", "Problem Solving", "Critical Thinking",
                "Emotional Intelligence", "Stress Management", "Creativity Workshop"
            ],
            "Product Training": [
                "Product Overview", "Feature Deep Dive", "Customer Use Cases",
                "Competitive Analysis", "Product Roadmap", "Technical Specifications"
            ],
            "Sales Training": [
                "Sales Fundamentals", "Objection Handling", "Negotiation Skills",
                "CRM Training", "Lead Generation", "Customer Relationship Management"
            ]
        }
        
        programs = []
        
        for i in range(count):
            category = random.choice(categories)
            name = random.choice(program_names[category])
            
            program = TrainingProgram(
                name=f"{name} - {fake.year()}",
                description=fake.text(max_nb_chars=300),
                category=category,
                duration_hours=random.choice([4, 8, 16, 24, 32, 40]),
                cost_per_participant=random.randint(200, 2000),
                max_participants=random.choice([None, 10, 15, 20, 25, 30]),
                learning_objectives=fake.text(max_nb_chars=200),
                status=random.choice([TrainingStatus.ACTIVE] * 7 + [TrainingStatus.COMPLETED] * 2 + [TrainingStatus.DRAFT]),
                start_date=fake.date_between(start_date='-1y', end_date='+3m'),
                end_date=fake.date_between(start_date='+1m', end_date='+6m'),
                instructor_name=fake.name(),
                created_at=fake.date_time_between(start_date='-1y', end_date='now'),
                updated_at=fake.date_time_between(start_date='-6m', end_date='now')
            )
            
            programs.append(program)
            self.db.add(program)
        
        self.db.commit()
        return programs
    
    def generate_training_enrollments(self, employees, training_programs, count):
        """Generate sample training enrollments"""
        enrollments = []
        
        for i in range(count):
            employee = random.choice(employees)
            program = random.choice(training_programs)
            
            # Check if this employee is already enrolled in this program
            existing = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.employee_id == employee.id,
                TrainingEnrollment.training_program_id == program.id
            ).first()
            
            if existing:
                continue  # Skip duplicate enrollments
            
            enrollment_date = fake.date_time_between(start_date='-6m', end_date='now')
            start_date = enrollment_date + timedelta(days=random.randint(1, 30))
            
            # Determine completion status
            completion_status = random.choices(
                ["enrolled", "in_progress", "completed", "dropped"],
                weights=[10, 20, 60, 10]
            )[0]
            
            completion_date = None
            if completion_status == "completed":
                completion_date = start_date + timedelta(days=random.randint(1, 60))
            
            enrollment = TrainingEnrollment(
                employee_id=employee.id,
                training_program_id=program.id,
                enrollment_date=enrollment_date,
                start_date=start_date,
                completion_date=completion_date,
                completion_status=completion_status,
                attendance_percentage=random.uniform(60, 100) if completion_status != "enrolled" else 0,
                satisfaction_score=random.uniform(3.0, 5.0) if completion_status == "completed" else None,
                engagement_score=random.uniform(5.0, 10.0) if completion_status != "enrolled" else None,
                time_spent_hours=random.uniform(program.duration_hours * 0.5, program.duration_hours * 1.2) if completion_status != "enrolled" else 0,
                created_at=enrollment_date,
                updated_at=fake.date_time_between(start_date=enrollment_date, end_date=datetime.now())
            )
            
            enrollments.append(enrollment)
            self.db.add(enrollment)
        
        self.db.commit()
        return enrollments
    
    def generate_assessments(self, enrollments, count):
        """Generate sample assessments"""
        assessments = []
        
        for i in range(count):
            enrollment = random.choice(enrollments)
            assessment_type = random.choice([AssessmentType.PRE_TRAINING, AssessmentType.POST_TRAINING, AssessmentType.FOLLOW_UP])
            
            # Base score depends on assessment type
            if assessment_type == AssessmentType.PRE_TRAINING:
                base_score = random.uniform(40, 70)
            elif assessment_type == AssessmentType.POST_TRAINING:
                base_score = random.uniform(60, 95)
            else:  # FOLLOW_UP
                base_score = random.uniform(55, 90)
            
            assessment = Assessment(
                employee_id=enrollment.employee_id,
                training_program_id=enrollment.training_program_id,
                assessment_type=assessment_type,
                score=base_score,
                max_score=100.0,
                assessment_date=fake.date_time_between(
                    start_date=enrollment.enrollment_date,
                    end_date=enrollment.completion_date or datetime.now()
                ),
                skills_assessed=fake.json(),
                notes=fake.text(max_nb_chars=150) if random.random() < 0.3 else None,
                created_at=fake.date_time_between(start_date='-6m', end_date='now')
            )
            
            assessments.append(assessment)
            self.db.add(assessment)
        
        self.db.commit()
        return assessments
    
    def generate_performance_metrics(self, employees, count):
        """Generate sample performance metrics"""
        metric_names = [
            "Sales Revenue", "Customer Satisfaction", "Project Completion Rate",
            "Code Quality Score", "Response Time", "Productivity Index",
            "Goal Achievement", "Team Collaboration", "Innovation Score",
            "Efficiency Rating", "Quality Score", "Customer Retention"
        ]
        
        metrics = []
        
        for i in range(count):
            employee = random.choice(employees)
            metric_name = random.choice(metric_names)
            
            # Generate realistic metric values based on metric type
            if "Rate" in metric_name or "Satisfaction" in metric_name:
                value = random.uniform(60, 100)
                unit = "%"
            elif "Revenue" in metric_name:
                value = random.uniform(10000, 100000)
                unit = "USD"
            elif "Time" in metric_name:
                value = random.uniform(1, 24)
                unit = "hours"
            else:
                value = random.uniform(1, 10)
                unit = "score"
            
            measurement_date = fake.date_time_between(start_date='-1y', end_date='now')
            
            metric = PerformanceMetric(
                employee_id=employee.id,
                metric_name=metric_name,
                metric_value=value,
                metric_unit=unit,
                measurement_date=measurement_date,
                period_start=measurement_date - timedelta(days=30),
                period_end=measurement_date,
                target_value=value * random.uniform(0.8, 1.2),
                notes=fake.text(max_nb_chars=100) if random.random() < 0.2 else None,
                created_at=measurement_date
            )
            
            metrics.append(metric)
            self.db.add(metric)
        
        self.db.commit()
        return metrics
    
    def generate_roi_records(self, training_programs, count):
        """Generate sample ROI records"""
        roi_records = []
        
        selected_programs = random.sample(training_programs, min(count, len(training_programs)))
        
        for program in selected_programs:
            # Get enrollment count for this program
            enrollment_count = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.training_program_id == program.id
            ).count()
            
            if enrollment_count == 0:
                continue
            
            total_cost = program.cost_per_participant * enrollment_count
            productivity_improvement = random.uniform(-5, 50)  # Can be negative
            revenue_impact = total_cost * random.uniform(0.5, 3.0) if productivity_improvement > 0 else None
            retention_impact = random.uniform(-10, 30)
            
            roi_percentage = None
            if revenue_impact and total_cost > 0:
                roi_percentage = ((revenue_impact - total_cost) / total_cost) * 100
            
            roi_record = TrainingROI(
                training_program_id=program.id,
                total_cost=total_cost,
                participant_count=enrollment_count,
                productivity_improvement=productivity_improvement,
                revenue_impact=revenue_impact,
                retention_impact=retention_impact,
                roi_percentage=roi_percentage,
                calculation_date=fake.date_time_between(start_date='-3m', end_date='now'),
                calculation_period_months=random.choice([6, 12, 18, 24]),
                notes=fake.text(max_nb_chars=150) if random.random() < 0.3 else None,
                created_at=fake.date_time_between(start_date='-3m', end_date='now')
            )
            
            roi_records.append(roi_record)
            self.db.add(roi_record)
        
        self.db.commit()
        return roi_records
    
    def generate_engagement_metrics(self, training_programs, count):
        """Generate sample engagement metrics"""
        engagement_metrics = []
        
        for i in range(count):
            program = random.choice(training_programs)
            
            # Get actual enrollment data for this program
            enrollments = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.training_program_id == program.id
            ).all()
            
            if not enrollments:
                continue
            
            total_enrolled = len(enrollments)
            total_started = len([e for e in enrollments if e.start_date])
            total_completed = len([e for e in enrollments if e.completion_status == "completed"])
            total_dropped = len([e for e in enrollments if e.completion_status == "dropped"])
            
            completion_times = [
                (e.completion_date - e.start_date).total_seconds() / 3600
                for e in enrollments 
                if e.start_date and e.completion_date
            ]
            avg_completion_time = sum(completion_times) / len(completion_times) if completion_times else None
            
            satisfaction_scores = [e.satisfaction_score for e in enrollments if e.satisfaction_score]
            avg_satisfaction = sum(satisfaction_scores) / len(satisfaction_scores) if satisfaction_scores else None
            
            engagement_scores = [e.engagement_score for e in enrollments if e.engagement_score]
            avg_engagement = sum(engagement_scores) / len(engagement_scores) if engagement_scores else None
            
            completion_rate = (total_completed / total_enrolled * 100) if total_enrolled > 0 else 0
            dropout_rate = (total_dropped / total_enrolled * 100) if total_enrolled > 0 else 0
            
            metric = EngagementMetric(
                training_program_id=program.id,
                metric_date=fake.date_time_between(start_date='-2m', end_date='now'),
                total_enrolled=total_enrolled,
                total_started=total_started,
                total_completed=total_completed,
                total_dropped=total_dropped,
                average_completion_time_hours=avg_completion_time,
                average_satisfaction_score=avg_satisfaction,
                average_engagement_score=avg_engagement,
                completion_rate=completion_rate,
                dropout_rate=dropout_rate,
                created_at=fake.date_time_between(start_date='-2m', end_date='now')
            )
            
            engagement_metrics.append(metric)
            self.db.add(metric)
        
        self.db.commit()
        return engagement_metrics
    
    def print_summary_statistics(self):
        """Print summary statistics of generated data"""
        print("\n📊 Data Summary Statistics:")
        print("=" * 50)
        
        employee_count = self.db.query(Employee).count()
        program_count = self.db.query(TrainingProgram).count()
        enrollment_count = self.db.query(TrainingEnrollment).count()
        assessment_count = self.db.query(Assessment).count()
        metric_count = self.db.query(PerformanceMetric).count()
        roi_count = self.db.query(TrainingROI).count()
        engagement_count = self.db.query(EngagementMetric).count()
        
        print(f"👥 Employees: {employee_count}")
        print(f"🎓 Training Programs: {program_count}")
        print(f"📝 Enrollments: {enrollment_count}")
        print(f"📊 Assessments: {assessment_count}")
        print(f"📈 Performance Metrics: {metric_count}")
        print(f"💰 ROI Records: {roi_count}")
        print(f"🎯 Engagement Metrics: {engagement_count}")
        
        # Department breakdown
        departments = self.db.query(Employee.department).distinct().all()
        print(f"\n🏢 Departments: {len(departments)}")
        for dept in departments:
            count = self.db.query(Employee).filter(Employee.department == dept[0]).count()
            print(f"   • {dept[0]}: {count} employees")
        
        # Training categories
        categories = self.db.query(TrainingProgram.category).distinct().all()
        print(f"\n📚 Training Categories: {len(categories)}")
        for cat in categories:
            count = self.db.query(TrainingProgram).filter(TrainingProgram.category == cat[0]).count()
            print(f"   • {cat[0]}: {count} programs")
        
        # Completion statistics
        completed_enrollments = self.db.query(TrainingEnrollment).filter(
            TrainingEnrollment.completion_status == "completed"
        ).count()
        completion_rate = (completed_enrollments / enrollment_count * 100) if enrollment_count > 0 else 0
        print(f"\n✅ Overall Completion Rate: {completion_rate:.1f}%")
        
        print("=" * 50)
        print("🎉 Sample data generation completed successfully!")
        print("You can now start the application and explore the dashboard.")

def main():
    """Main function to generate sample data"""
    with SampleDataGenerator() as generator:
        generator.generate_all_data()

if __name__ == "__main__":
    main()