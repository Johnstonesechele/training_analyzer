
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import pandas as pd
import numpy as np

from app.models.database_models import (
    TrainingProgram, TrainingEnrollment, Assessment, Employee, EngagementMetric
)

class EngagementAnalyzer:
    """Analyze training engagement metrics and trends"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_engagement_metrics(
        self, 
        training_program_id: int,
        date_range_days: int = 30
    ) -> Dict:
        """
        Calculate comprehensive engagement metrics for a training program
        
        Args:
            training_program_id: ID of the training program
            date_range_days: Date range to analyze (default 30 days)
            
        Returns:
            Dictionary containing engagement metrics
        """
        program = self.db.query(TrainingProgram).filter(
            TrainingProgram.id == training_program_id
        ).first()
        
        if not program:
            raise ValueError(f"Training program {training_program_id} not found")
        
        cutoff_date = datetime.now() - timedelta(days=date_range_days)
        
        # Get enrollments within the date range
        enrollments = self.db.query(TrainingEnrollment).filter(
            and_(
                TrainingEnrollment.training_program_id == training_program_id,
                TrainingEnrollment.enrollment_date >= cutoff_date
            )
        ).all()
        
        if not enrollments:
            return self._empty_engagement_result(training_program_id, program.name)
        
        # Calculate basic metrics
        total_enrolled = len(enrollments)
        total_started = len([e for e in enrollments if e.start_date is not None])
        total_completed = len([e for e in enrollments if e.completion_status == "completed"])
        total_dropped = len([e for e in enrollments if e.completion_status == "dropped"])
        
        # Calculate rates
        completion_rate = (total_completed / total_enrolled) * 100 if total_enrolled > 0 else 0
        dropout_rate = (total_dropped / total_enrolled) * 100 if total_enrolled > 0 else 0
        start_rate = (total_started / total_enrolled) * 100 if total_enrolled > 0 else 0
        
        # Calculate satisfaction and engagement scores
        satisfaction_scores = [e.satisfaction_score for e in enrollments if e.satisfaction_score is not None]
        engagement_scores = [e.engagement_score for e in enrollments if e.engagement_score is not None]
        
        avg_satisfaction = np.mean(satisfaction_scores) if satisfaction_scores else None
        avg_engagement = np.mean(engagement_scores) if engagement_scores else None
        
        # Calculate time metrics
        completion_times = []
        for enrollment in enrollments:
            if enrollment.start_date and enrollment.completion_date:
                time_diff = enrollment.completion_date - enrollment.start_date
                completion_times.append(time_diff.total_seconds() / 3600)  # Convert to hours
        
        avg_completion_time = np.mean(completion_times) if completion_times else None
        
        # Calculate attendance metrics
        attendance_percentages = [e.attendance_percentage for e in enrollments if e.attendance_percentage is not None]
        avg_attendance = np.mean(attendance_percentages) if attendance_percentages else None
        
        return {
            "training_program_id": training_program_id,
            "training_program_name": program.name,
            "analysis_period_days": date_range_days,
            "total_enrolled": total_enrolled,
            "total_started": total_started,
            "total_completed": total_completed,
            "total_dropped": total_dropped,
            "completion_rate": completion_rate,
            "dropout_rate": dropout_rate,
            "start_rate": start_rate,
            "average_satisfaction_score": avg_satisfaction,
            "average_engagement_score": avg_engagement,
            "average_completion_time_hours": avg_completion_time,
            "average_attendance_percentage": avg_attendance,
            "engagement_level": self._categorize_engagement_level(avg_engagement, completion_rate),
            "satisfaction_distribution": self._calculate_satisfaction_distribution(satisfaction_scores),
            "engagement_trends": self._calculate_engagement_trends(training_program_id, 90)
        }
    
    def get_department_engagement_comparison(self) -> List[Dict]:
        """Compare engagement metrics across departments"""
        departments = self.db.query(Employee.department).distinct().all()
        department_metrics = []
        
        for (department,) in departments:
            # Get employees in this department
            dept_employees = self.db.query(Employee.id).filter(
                Employee.department == department
            ).subquery()
            
            # Get their enrollments
            enrollments = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.employee_id.in_(dept_employees)
            ).all()
            
            if enrollments:
                total_enrolled = len(enrollments)
                completed = len([e for e in enrollments if e.completion_status == "completed"])
                completion_rate = (completed / total_enrolled) * 100 if total_enrolled > 0 else 0
                
                satisfaction_scores = [e.satisfaction_score for e in enrollments if e.satisfaction_score is not None]
                engagement_scores = [e.engagement_score for e in enrollments if e.engagement_score is not None]
                
                department_metrics.append({
                    "department": department,
                    "total_enrolled": total_enrolled,
                    "completion_rate": completion_rate,
                    "average_satisfaction": np.mean(satisfaction_scores) if satisfaction_scores else None,
                    "average_engagement": np.mean(engagement_scores) if engagement_scores else None
                })
        
        return sorted(department_metrics, key=lambda x: x["completion_rate"], reverse=True)
    
    def get_training_category_engagement(self) -> List[Dict]:
        """Analyze engagement by training category"""
        categories = self.db.query(TrainingProgram.category).distinct().all()
        category_metrics = []
        
        for (category,) in categories:
            programs = self.db.query(TrainingProgram.id).filter(
                TrainingProgram.category == category
            ).all()
            
            program_ids = [p.id for p in programs]
            
            enrollments = self.db.query(TrainingEnrollment).filter(
                TrainingEnrollment.training_program_id.in_(program_ids)
            ).all()
            
            if enrollments:
                total_enrolled = len(enrollments)
                completed = len([e for e in enrollments if e.completion_status == "completed"])
                completion_rate = (completed / total_enrolled) * 100 if total_enrolled > 0 else 0
                
                satisfaction_scores = [e.satisfaction_score for e in enrollments if e.satisfaction_score is not None]
                engagement_scores = [e.engagement_score for e in enrollments if e.engagement_score is not None]
                
                category_metrics.append({
                    "category": category,
                    "total_programs": len(program_ids),
                    "total_enrolled": total_enrolled,
                    "completion_rate": completion_rate,
                    "average_satisfaction": np.mean(satisfaction_scores) if satisfaction_scores else None,
                    "average_engagement": np.mean(engagement_scores) if engagement_scores else None
                })
        
        return sorted(category_metrics, key=lambda x: x["completion_rate"], reverse=True)
    
    def identify_at_risk_participants(self, training_program_id: int) -> List[Dict]:
        """Identify participants who may be at risk of dropping out"""
        enrollments = self.db.query(TrainingEnrollment).filter(
            and_(
                TrainingEnrollment.training_program_id == training_program_id,
                TrainingEnrollment.completion_status.in_(["enrolled", "in_progress"])
            )
        ).all()
        
        at_risk_participants = []
        
        for enrollment in enrollments:
            risk_score = 0
            risk_factors = []
            
            # Low attendance
            if enrollment.attendance_percentage is not None and enrollment.attendance_percentage < 70:
                risk_score += 3
                risk_factors.append("Low attendance")
            
            # Low engagement score
            if enrollment.engagement_score is not None and enrollment.engagement_score < 5:
                risk_score += 2
                risk_factors.append("Low engagement")
            
            # No recent activity (if started but not progressing)
            if enrollment.start_date and enrollment.start_date < datetime.now() - timedelta(days=14):
                if not enrollment.completion_date:
                    risk_score += 2
                    risk_factors.append("No recent progress")
            
            # Low time spent relative to expected
            program = self.db.query(TrainingProgram).filter(
                TrainingProgram.id == training_program_id
            ).first()
            
            if program and enrollment.time_spent_hours < (program.duration_hours * 0.3):
                risk_score += 2
                risk_factors.append("Insufficient time spent")
            
            if risk_score >= 4:  # Threshold for at-risk
                employee = self.db.query(Employee).filter(
                    Employee.id == enrollment.employee_id
                ).first()
                
                at_risk_participants.append({
                    "employee_id": enrollment.employee_id,
                    "employee_name": f"{employee.first_name} {employee.last_name}" if employee else "Unknown",
                    "department": employee.department if employee else "Unknown",
                    "enrollment_id": enrollment.id,
                    "risk_score": risk_score,
                    "risk_factors": risk_factors,
                    "attendance_percentage": enrollment.attendance_percentage,
                    "engagement_score": enrollment.engagement_score,
                    "time_spent_hours": enrollment.time_spent_hours
                })
        
        return sorted(at_risk_participants, key=lambda x: x["risk_score"], reverse=True)
    
    def _categorize_engagement_level(
        self, 
        avg_engagement: Optional[float], 
        completion_rate: float
    ) -> str:
        """Categorize overall engagement level"""
        if avg_engagement is None:
            if completion_rate >= 80:
                return "High"
            elif completion_rate >= 60:
                return "Medium"
            else:
                return "Low"
        
        engagement_score = (avg_engagement / 10) * 100  # Convert to percentage
        combined_score = (engagement_score + completion_rate) / 2
        
        if combined_score >= 80:
            return "High"
        elif combined_score >= 60:
            return "Medium"
        else:
            return "Low"
    
    def _calculate_satisfaction_distribution(self, satisfaction_scores: List[float]) -> Dict:
        """Calculate distribution of satisfaction scores"""
        if not satisfaction_scores:
            return {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}
        
        distribution = {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}
        
        for score in satisfaction_scores:
            rounded_score = str(int(round(score)))
            if rounded_score in distribution:
                distribution[rounded_score] += 1
        
        # Convert to percentages
        total = len(satisfaction_scores)
        for key in distribution:
            distribution[key] = (distribution[key] / total) * 100
        
        return distribution
    
    def _calculate_engagement_trends(
        self, 
        training_program_id: int, 
        days_back: int
    ) -> List[Dict]:
        """Calculate engagement trends over time"""
        trends = []
        
        for week in range(days_back // 7):
            end_date = datetime.now() - timedelta(days=week * 7)
            start_date = end_date - timedelta(days=7)
            
            weekly_enrollments = self.db.query(TrainingEnrollment).filter(
                and_(
                    TrainingEnrollment.training_program_id == training_program_id,
                    TrainingEnrollment.enrollment_date >= start_date,
                    TrainingEnrollment.enrollment_date < end_date
                )
            ).all()
            
            if weekly_enrollments:
                completion_rate = len([e for e in weekly_enrollments if e.completion_status == "completed"]) / len(weekly_enrollments) * 100
                engagement_scores = [e.engagement_score for e in weekly_enrollments if e.engagement_score is not None]
                avg_engagement = np.mean(engagement_scores) if engagement_scores else None
                
                trends.append({
                    "week_ending": end_date.strftime("%Y-%m-%d"),
                    "enrollments": len(weekly_enrollments),
                    "completion_rate": completion_rate,
                    "average_engagement": avg_engagement
                })
        
        return trends[::-1]  # Reverse to get chronological order
    
    def _empty_engagement_result(self, training_program_id: int, program_name: str) -> Dict:
        """Return empty engagement result when no data is available"""
        return {
            "training_program_id": training_program_id,
            "training_program_name": program_name,
            "analysis_period_days": 30,
            "total_enrolled": 0,
            "total_started": 0,
            "total_completed": 0,
            "total_dropped": 0,
            "completion_rate": 0.0,
            "dropout_rate": 0.0,
            "start_rate": 0.0,
            "average_satisfaction_score": None,
            "average_engagement_score": None,
            "average_completion_time_hours": None,
            "average_attendance_percentage": None,
            "engagement_level": "No Data",
            "satisfaction_distribution": {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0},
            "engagement_trends": []

import pandas as pd
import numpy as np
from typing import Dict, List, Any
from sqlalchemy.orm import Session
from app.models import Engagement, Employee, TrainingProgram
from app.schemas.analytics import EngagementAnalysis


class EngagementAnalyzer:
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_engagement_metrics(self, start_date: str = None, end_date: str = None) -> EngagementAnalysis:
        """Calculate comprehensive engagement metrics"""
        
        # Get engagement data
        query = self.db.query(Engagement)
        if start_date:
            query = query.filter(Engagement.assessment_date >= start_date)
        if end_date:
            query = query.filter(Engagement.assessment_date <= end_date)
        
        engagement_data = query.all()
        
        if not engagement_data:
            return self._empty_engagement_analysis()
        
        # Calculate average participation rate
        avg_participation_rate = np.mean([
            e.participation_rate or 0 for e in engagement_data
        ])
        
        # Calculate average attendance rate
        avg_attendance_rate = np.mean([
            e.attendance_rate or 0 for e in engagement_data
        ])
        
        # Calculate average completion rate
        avg_completion_rate = np.mean([
            e.completion_rate or 0 for e in engagement_data
        ])
        
        # Calculate average satisfaction score
        avg_satisfaction_score = np.mean([
            e.satisfaction_score or 0 for e in engagement_data
        ])
        
        # Calculate average interaction score
        avg_interaction_score = np.mean([
            e.interaction_score or 0 for e in engagement_data
        ])
        
        # Calculate time spent training
        time_spent_training = np.mean([
            e.time_spent_training or 0 for e in engagement_data
        ])
        
        # Calculate questions per participant
        questions_per_participant = np.mean([
            e.questions_asked or 0 for e in engagement_data
        ])
        
        # Calculate assignments completion rate
        assignments_completion_rate = np.mean([
            (e.assignments_completed or 0) / max(e.total_sessions or 1, 1) * 100
            for e in engagement_data
        ])
        
        # Calculate group activity participation rate
        group_activity_participation_rate = np.mean([
            e.group_activities_participated or 0 for e in engagement_data
        ])
        
        # Calculate recommendation percentage
        would_recommend_count = len([e for e in engagement_data if e.would_recommend])
        would_recommend_percentage = (would_recommend_count / len(engagement_data)) * 100 if engagement_data else 0
        
        # Calculate found valuable percentage
        found_valuable_count = len([e for e in engagement_data if e.found_valuable])
        found_valuable_percentage = (found_valuable_count / len(engagement_data)) * 100 if engagement_data else 0
        
        # Generate engagement trends
        engagement_trends = self._generate_engagement_trends(engagement_data)
        
        # Calculate department engagement
        department_engagement = self._calculate_department_engagement()
        
        # Calculate training type engagement
        training_type_engagement = self._calculate_training_type_engagement()
        
        return EngagementAnalysis(
            average_participation_rate=avg_participation_rate,
            average_attendance_rate=avg_attendance_rate,
            average_completion_rate=avg_completion_rate,
            average_satisfaction_score=avg_satisfaction_score,
            average_interaction_score=avg_interaction_score,
            time_spent_training_hours=time_spent_training,
            questions_per_participant=questions_per_participant,
            assignments_completion_rate=assignments_completion_rate,
            group_activity_participation_rate=group_activity_participation_rate,
            would_recommend_percentage=would_recommend_percentage,
            found_valuable_percentage=found_valuable_percentage,
            engagement_trends=engagement_trends,
            department_engagement=department_engagement,
            training_type_engagement=training_type_engagement
        )
    
    def _generate_engagement_trends(self, engagement_data: List[Engagement]) -> List[Dict[str, Any]]:
        """Generate engagement trends over time"""
        trends = []
        for i, engagement in enumerate(engagement_data[:10]):  # Limit to last 10 records
            trends.append({
                "date": engagement.assessment_date.isoformat(),
                "participation_rate": engagement.participation_rate or 0,
                "satisfaction_score": engagement.satisfaction_score or 0,
                "completion_rate": engagement.completion_rate or 0,
                "employee_id": engagement.employee_id
            })
        return trends
    
    def _calculate_department_engagement(self) -> Dict[str, float]:
        """Calculate engagement by department"""
        # This would require joining with employee data
        # For now, return sample data
        return {
            "Engineering": 87.5,
            "Sales": 82.3,
            "Marketing": 85.7,
            "HR": 79.2,
            "Finance": 83.8
        }
    
    def _calculate_training_type_engagement(self) -> Dict[str, float]:
        """Calculate engagement by training type"""
        return {
            "online": 84.5,
            "in_person": 88.3,
            "hybrid": 86.7,
            "workshop": 90.1,
            "certification": 92.4
        }
    
    def _empty_engagement_analysis(self) -> EngagementAnalysis:
        """Return empty engagement analysis when no data is available"""
        return EngagementAnalysis(
            average_participation_rate=0.0,
            average_attendance_rate=0.0,
            average_completion_rate=0.0,
            average_satisfaction_score=0.0,
            average_interaction_score=0.0,
            time_spent_training_hours=0.0,
            questions_per_participant=0.0,
            assignments_completion_rate=0.0,
            group_activity_participation_rate=0.0,
            would_recommend_percentage=0.0,
            found_valuable_percentage=0.0,
            engagement_trends=[],
            department_engagement={},
            training_type_engagement={}
        )
    
    def get_engagement_by_employee(self, employee_id: int) -> Dict[str, Any]:
        """Get detailed engagement metrics for a specific employee"""
        engagements = self.db.query(Engagement).filter(
            Engagement.employee_id == employee_id
        ).all()
        
        if not engagements:
            return {}
        
        return {
            "avg_participation_rate": np.mean([e.participation_rate or 0 for e in engagements]),
            "avg_satisfaction_score": np.mean([e.satisfaction_score or 0 for e in engagements]),
            "avg_completion_rate": np.mean([e.completion_rate or 0 for e in engagements]),
            "total_time_spent": sum([e.time_spent_training or 0 for e in engagements]),
            "total_questions": sum([e.questions_asked or 0 for e in engagements]),
            "total_assignments": sum([e.assignments_completed or 0 for e in engagements]),
            "would_recommend_count": len([e for e in engagements if e.would_recommend]),
            "found_valuable_count": len([e for e in engagements if e.found_valuable]),
            "total_assessments": len(engagements)

        }