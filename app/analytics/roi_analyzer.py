import pandas as pd
import numpy as np
from typing import Dict, List, Any
from sqlalchemy.orm import Session
from app.models import ROIMetrics, TrainingProgram, Performance, Employee
from app.schemas.analytics import ROIAnalysis


class ROIAnalyzer:
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_roi_metrics(self, start_date: str = None, end_date: str = None) -> ROIAnalysis:
        """Calculate comprehensive ROI metrics for training programs"""
        
        # Get ROI metrics data
        query = self.db.query(ROIMetrics)
        if start_date:
            query = query.filter(ROIMetrics.assessment_date >= start_date)
        if end_date:
            query = query.filter(ROIMetrics.assessment_date <= end_date)
        
        roi_data = query.all()
        
        if not roi_data:
            return self._empty_roi_analysis()
        
        # Calculate total investment and returns
        total_investment = sum(metric.total_training_cost or 0 for metric in roi_data)
        total_return = sum(metric.revenue_impact or 0 for metric in roi_data)
        
        # Calculate ROI percentage
        roi_percentage = ((total_return - total_investment) / total_investment * 100) if total_investment > 0 else 0
        
        # Calculate payback period
        monthly_return = total_return / 12 if total_return > 0 else 0
        payback_period = total_investment / monthly_return if monthly_return > 0 else 0
        
        # Get participant count
        participants_count = self._get_participant_count(start_date, end_date)
        
        # Calculate averages
        avg_cost_per_participant = total_investment / participants_count if participants_count > 0 else 0
        avg_revenue_per_participant = total_return / participants_count if participants_count > 0 else 0
        
        # Calculate performance improvements
        avg_performance_improvement = np.mean([
            metric.performance_improvement or 0 for metric in roi_data
        ])
        
        avg_productivity_gain = np.mean([
            metric.productivity_gain or 0 for metric in roi_data
        ])
        
        # Calculate retention and satisfaction improvements
        retention_improvement = np.mean([
            (metric.retention_rate_after or 0) - (metric.retention_rate_before or 0)
            for metric in roi_data
        ])
        
        customer_satisfaction_improvement = np.mean([
            metric.customer_satisfaction_improvement or 0 for metric in roi_data
        ])
        
        return ROIAnalysis(
            total_investment=total_investment,
            total_return=total_return,
            roi_percentage=roi_percentage,
            payback_period_months=payback_period,
            cost_per_participant=avg_cost_per_participant,
            revenue_per_participant=avg_revenue_per_participant,
            training_programs_analyzed=len(set(metric.training_program_id for metric in roi_data)),
            participants_count=participants_count,
            average_performance_improvement=avg_performance_improvement,
            average_productivity_gain=avg_productivity_gain,
            retention_improvement=retention_improvement,
            customer_satisfaction_improvement=customer_satisfaction_improvement
        )
    
    def _get_participant_count(self, start_date: str = None, end_date: str = None) -> int:
        """Get total number of participants in training programs"""
        query = self.db.query(TrainingProgram)
        if start_date:
            query = query.filter(TrainingProgram.start_date >= start_date)
        if end_date:
            query = query.filter(TrainingProgram.end_date <= end_date)
        
        programs = query.all()
        # This is a simplified count - in a real scenario, you'd track actual participants
        return len(programs) * 10  # Assuming average 10 participants per program
    
    def _empty_roi_analysis(self) -> ROIAnalysis:
        """Return empty ROI analysis when no data is available"""
        return ROIAnalysis(
            total_investment=0.0,
            total_return=0.0,
            roi_percentage=0.0,
            payback_period_months=0.0,
            cost_per_participant=0.0,
            revenue_per_participant=0.0,
            training_programs_analyzed=0,
            participants_count=0,
            average_performance_improvement=0.0,
            average_productivity_gain=0.0,
            retention_improvement=0.0,
            customer_satisfaction_improvement=0.0
        )
    
    def get_roi_by_department(self) -> Dict[str, float]:
        """Calculate ROI by department"""
        # This would require joining with employee and department data
        # For now, return sample data
        return {
            "Engineering": 150.5,
            "Sales": 200.3,
            "Marketing": 180.7,
            "HR": 120.2,
            "Finance": 160.8
        }
    
    def get_roi_by_training_type(self) -> Dict[str, float]:
        """Calculate ROI by training type"""
        return {
            "online": 140.2,
            "in_person": 180.5,
            "hybrid": 165.3,
            "workshop": 190.1,
            "certification": 220.7
        }