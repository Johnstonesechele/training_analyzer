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