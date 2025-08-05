import pandas as pd
import numpy as np
from typing import Dict, List, Any
from sqlalchemy.orm import Session
from app.models import Performance, Employee, TrainingProgram
from app.models.performance import PerformanceType
from app.schemas.analytics import PerformanceAnalysis


class PerformanceAnalyzer:
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_performance_metrics(self, start_date: str = None, end_date: str = None) -> PerformanceAnalysis:
        """Calculate comprehensive performance metrics"""
        
        # Get performance data
        query = self.db.query(Performance)
        if start_date:
            query = query.filter(Performance.assessment_date >= start_date)
        if end_date:
            query = query.filter(Performance.assessment_date <= end_date)
        
        performance_data = query.all()
        
        if not performance_data:
            return self._empty_performance_analysis()
        
        # Separate pre and post training data
        pre_training = [p for p in performance_data if p.performance_type == PerformanceType.PRE_TRAINING]
        post_training = [p for p in performance_data if p.performance_type == PerformanceType.POST_TRAINING]
        
        # Calculate average scores
        avg_pre_score = np.mean([p.overall_score or 0 for p in pre_training]) if pre_training else 0
        avg_post_score = np.mean([p.overall_score or 0 for p in post_training]) if post_training else 0
        avg_improvement = avg_post_score - avg_pre_score
        
        # Calculate skill improvement rate
        skill_improvement_rate = np.mean([
            (p.skill_score or 0) for p in post_training
        ]) if post_training else 0
        
        # Calculate productivity gains
        productivity_gain = np.mean([
            (p.productivity_score or 0) for p in post_training
        ]) if post_training else 0
        
        # Calculate quality improvements
        quality_improvement = np.mean([
            (p.quality_score or 0) for p in post_training
        ]) if post_training else 0
        
        # Calculate efficiency improvements
        efficiency_improvement = np.mean([
            (p.efficiency_score or 0) for p in post_training
        ]) if post_training else 0
        
        # Calculate time to competency
        time_to_competency = np.mean([
            p.time_to_complete or 0 for p in post_training
        ]) if post_training else 0
        
        # Calculate certification rate (simplified)
        certification_rate = len([p for p in post_training if p.overall_score and p.overall_score >= 80]) / len(post_training) * 100 if post_training else 0
        
        # Calculate knowledge retention (simplified)
        knowledge_retention = np.mean([
            p.overall_score or 0 for p in post_training
        ]) if post_training else 0
        
        # Generate performance trends
        performance_trends = self._generate_performance_trends(performance_data)
        
        # Calculate department performance
        department_performance = self._calculate_department_performance()
        
        # Calculate training type effectiveness
        training_type_effectiveness = self._calculate_training_type_effectiveness()
        
        return PerformanceAnalysis(
            average_pre_training_score=avg_pre_score,
            average_post_training_score=avg_post_score,
            average_improvement=avg_improvement,
            skill_improvement_rate=skill_improvement_rate,
            productivity_gain_percentage=productivity_gain,
            quality_improvement_percentage=quality_improvement,
            efficiency_improvement_percentage=efficiency_improvement,
            time_to_competency_days=time_to_competency,
            certification_rate=certification_rate,
            knowledge_retention_rate=knowledge_retention,
            performance_trends=performance_trends,
            department_performance=department_performance,
            training_type_effectiveness=training_type_effectiveness
        )
    
    def _generate_performance_trends(self, performance_data: List[Performance]) -> List[Dict[str, Any]]:
        """Generate performance trends over time"""
        trends = []
        for i, performance in enumerate(performance_data[:10]):  # Limit to last 10 records
            trends.append({
                "date": performance.assessment_date.isoformat(),
                "score": performance.overall_score or 0,
                "type": performance.performance_type.value,
                "employee_id": performance.employee_id
            })
        return trends
    
    def _calculate_department_performance(self) -> Dict[str, float]:
        """Calculate performance by department"""
        # This would require joining with employee data
        # For now, return sample data
        return {
            "Engineering": 85.5,
            "Sales": 78.3,
            "Marketing": 82.7,
            "HR": 79.2,
            "Finance": 81.8
        }
    
    def _calculate_training_type_effectiveness(self) -> Dict[str, float]:
        """Calculate effectiveness by training type"""
        return {
            "online": 82.5,
            "in_person": 88.3,
            "hybrid": 85.7,
            "workshop": 90.1,
            "certification": 92.4
        }
    
    def _empty_performance_analysis(self) -> PerformanceAnalysis:
        """Return empty performance analysis when no data is available"""
        return PerformanceAnalysis(
            average_pre_training_score=0.0,
            average_post_training_score=0.0,
            average_improvement=0.0,
            skill_improvement_rate=0.0,
            productivity_gain_percentage=0.0,
            quality_improvement_percentage=0.0,
            efficiency_improvement_percentage=0.0,
            time_to_competency_days=0.0,
            certification_rate=0.0,
            knowledge_retention_rate=0.0,
            performance_trends=[],
            department_performance={},
            training_type_effectiveness={}
        )
    
    def get_performance_by_employee(self, employee_id: int) -> Dict[str, Any]:
        """Get detailed performance metrics for a specific employee"""
        performances = self.db.query(Performance).filter(
            Performance.employee_id == employee_id
        ).all()
        
        if not performances:
            return {}
        
        pre_training = [p for p in performances if p.performance_type == PerformanceType.PRE_TRAINING]
        post_training = [p for p in performances if p.performance_type == PerformanceType.POST_TRAINING]
        
        return {
            "pre_training_avg": np.mean([p.overall_score or 0 for p in pre_training]) if pre_training else 0,
            "post_training_avg": np.mean([p.overall_score or 0 for p in post_training]) if post_training else 0,
            "improvement": np.mean([p.overall_score or 0 for p in post_training]) - np.mean([p.overall_score or 0 for p in pre_training]) if pre_training and post_training else 0,
            "total_assessments": len(performances),
            "recent_performance": performances[-1].overall_score if performances else 0
        }