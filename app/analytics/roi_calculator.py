from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import pandas as pd
import numpy as np

from app.models.database_models import (
    TrainingProgram, TrainingEnrollment, Assessment, PerformanceMetric,
    TrainingROI, Employee, AssessmentType
)

class ROICalculator:
    """Calculate Return on Investment for training programs"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_training_roi(
        self, 
        training_program_id: int,
        calculation_period_months: int = 12
    ) -> Dict:
        """
        Calculate comprehensive ROI for a training program
        
        Args:
            training_program_id: ID of the training program
            calculation_period_months: Period to calculate ROI over (default 12 months)
            
        Returns:
            Dictionary containing ROI metrics
        """
        program = self.db.query(TrainingProgram).filter(
            TrainingProgram.id == training_program_id
        ).first()
        
        if not program:
            raise ValueError(f"Training program {training_program_id} not found")
        
        # Get all enrollments for this program
        enrollments = self.db.query(TrainingEnrollment).filter(
            TrainingEnrollment.training_program_id == training_program_id
        ).all()
        
        if not enrollments:
            return self._empty_roi_result(training_program_id)
        
        # Calculate direct costs
        total_cost = self._calculate_total_costs(program, enrollments)
        
        # Calculate performance improvements
        performance_improvement = self._calculate_performance_improvement(
            training_program_id, calculation_period_months
        )
        
        # Calculate productivity gains
        productivity_gains = self._calculate_productivity_gains(
            enrollments, calculation_period_months
        )
        
        # Calculate retention impact
        retention_impact = self._calculate_retention_impact(
            enrollments, calculation_period_months
        )
        
        # Calculate revenue impact
        revenue_impact = self._calculate_revenue_impact(
            performance_improvement, productivity_gains, enrollments
        )
        
        # Calculate final ROI
        roi_percentage = self._calculate_roi_percentage(total_cost, revenue_impact)
        
        return {
            "training_program_id": training_program_id,
            "training_program_name": program.name,
            "calculation_period_months": calculation_period_months,
            "total_cost": total_cost,
            "participant_count": len(enrollments),
            "performance_improvement_percentage": performance_improvement,
            "productivity_gains": productivity_gains,
            "retention_impact_percentage": retention_impact,
            "revenue_impact": revenue_impact,
            "roi_percentage": roi_percentage,
            "payback_period_months": self._calculate_payback_period(
                total_cost, revenue_impact, calculation_period_months
            ),
            "net_benefit": revenue_impact - total_cost if revenue_impact else -total_cost
        }
    
    def _calculate_total_costs(
        self, 
        program: TrainingProgram, 
        enrollments: List[TrainingEnrollment]
    ) -> float:
        """Calculate total costs including direct and indirect costs"""
        # Direct training costs
        direct_costs = program.cost_per_participant * len(enrollments)
        
        # Indirect costs (employee time)
        total_time_cost = 0
        for enrollment in enrollments:
            if enrollment.employee and enrollment.employee.salary:
                hourly_rate = enrollment.employee.salary / (52 * 40)  # Weekly hours
                time_cost = (enrollment.time_spent_hours or program.duration_hours) * hourly_rate
                total_time_cost += time_cost
        
        return direct_costs + total_time_cost
    
    def _calculate_performance_improvement(
        self, 
        training_program_id: int, 
        period_months: int
    ) -> float:
        """Calculate average performance improvement from pre/post assessments"""
        # Get pre and post training assessments
        pre_assessments = self.db.query(Assessment).filter(
            and_(
                Assessment.training_program_id == training_program_id,
                Assessment.assessment_type == AssessmentType.PRE_TRAINING
            )
        ).all()
        
        post_assessments = self.db.query(Assessment).filter(
            and_(
                Assessment.training_program_id == training_program_id,
                Assessment.assessment_type == AssessmentType.POST_TRAINING
            )
        ).all()
        
        if not pre_assessments or not post_assessments:
            return 0.0
        
        # Match pre and post assessments by employee
        improvements = []
        pre_scores = {a.employee_id: a.score for a in pre_assessments}
        
        for post_assessment in post_assessments:
            employee_id = post_assessment.employee_id
            if employee_id in pre_scores:
                pre_score = pre_scores[employee_id]
                post_score = post_assessment.score
                if pre_score > 0:  # Avoid division by zero
                    improvement = ((post_score - pre_score) / pre_score) * 100
                    improvements.append(improvement)
        
        return np.mean(improvements) if improvements else 0.0
    
    def _calculate_productivity_gains(
        self, 
        enrollments: List[TrainingEnrollment], 
        period_months: int
    ) -> float:
        """Calculate productivity gains based on performance metrics"""
        total_productivity_gain = 0
        cutoff_date = datetime.now() - timedelta(days=period_months * 30)
        
        for enrollment in enrollments:
            if enrollment.completion_date and enrollment.completion_date >= cutoff_date:
                # Get performance metrics before and after training
                before_metrics = self.db.query(PerformanceMetric).filter(
                    and_(
                        PerformanceMetric.employee_id == enrollment.employee_id,
                        PerformanceMetric.measurement_date < enrollment.start_date
                    )
                ).order_by(PerformanceMetric.measurement_date.desc()).limit(3).all()
                
                after_metrics = self.db.query(PerformanceMetric).filter(
                    and_(
                        PerformanceMetric.employee_id == enrollment.employee_id,
                        PerformanceMetric.measurement_date > enrollment.completion_date
                    )
                ).order_by(PerformanceMetric.measurement_date.asc()).limit(3).all()
                
                if before_metrics and after_metrics:
                    before_avg = np.mean([m.metric_value for m in before_metrics])
                    after_avg = np.mean([m.metric_value for m in after_metrics])
                    
                    if before_avg > 0:
                        productivity_gain = ((after_avg - before_avg) / before_avg) * 100
                        total_productivity_gain += productivity_gain
        
        return total_productivity_gain / len(enrollments) if enrollments else 0.0
    
    def _calculate_retention_impact(
        self, 
        enrollments: List[TrainingEnrollment], 
        period_months: int
    ) -> float:
        """Calculate impact on employee retention"""
        cutoff_date = datetime.now() - timedelta(days=period_months * 30)
        trained_employees = [e.employee_id for e in enrollments 
                           if e.completion_date and e.completion_date >= cutoff_date]
        
        if not trained_employees:
            return 0.0
        
        # Calculate retention rate for trained employees
        active_trained = self.db.query(Employee).filter(
            and_(
                Employee.id.in_(trained_employees),
                Employee.status == "active"
            )
        ).count()
        
        trained_retention_rate = (active_trained / len(trained_employees)) * 100
        
        # Calculate overall retention rate for comparison
        total_employees = self.db.query(Employee).count()
        active_employees = self.db.query(Employee).filter(
            Employee.status == "active"
        ).count()
        
        overall_retention_rate = (active_employees / total_employees) * 100 if total_employees > 0 else 0
        
        return trained_retention_rate - overall_retention_rate
    
    def _calculate_revenue_impact(
        self, 
        performance_improvement: float,
        productivity_gains: float,
        enrollments: List[TrainingEnrollment]
    ) -> Optional[float]:
        """Calculate revenue impact based on improvements"""
        if not enrollments:
            return None
        
        # Estimate revenue impact based on salary improvements
        total_revenue_impact = 0
        
        for enrollment in enrollments:
            if enrollment.employee and enrollment.employee.salary:
                # Assume performance improvement translates to revenue
                # This is a simplified calculation - in reality, this would be more complex
                annual_salary = enrollment.employee.salary
                
                # Conservative estimate: 50% of performance improvement translates to revenue
                performance_revenue = (performance_improvement / 100) * annual_salary * 0.5
                productivity_revenue = (productivity_gains / 100) * annual_salary * 0.3
                
                total_revenue_impact += performance_revenue + productivity_revenue
        
        return total_revenue_impact if total_revenue_impact > 0 else None
    
    def _calculate_roi_percentage(
        self, 
        total_cost: float, 
        revenue_impact: Optional[float]
    ) -> Optional[float]:
        """Calculate ROI percentage"""
        if not revenue_impact or total_cost <= 0:
            return None
        
        return ((revenue_impact - total_cost) / total_cost) * 100
    
    def _calculate_payback_period(
        self, 
        total_cost: float, 
        revenue_impact: Optional[float],
        period_months: int
    ) -> Optional[float]:
        """Calculate payback period in months"""
        if not revenue_impact or revenue_impact <= 0:
            return None
        
        monthly_benefit = revenue_impact / period_months
        return total_cost / monthly_benefit if monthly_benefit > 0 else None
    
    def _empty_roi_result(self, training_program_id: int) -> Dict:
        """Return empty ROI result when no data is available"""
        program = self.db.query(TrainingProgram).filter(
            TrainingProgram.id == training_program_id
        ).first()
        
        return {
            "training_program_id": training_program_id,
            "training_program_name": program.name if program else "Unknown",
            "calculation_period_months": 12,
            "total_cost": 0.0,
            "participant_count": 0,
            "performance_improvement_percentage": 0.0,
            "productivity_gains": 0.0,
            "retention_impact_percentage": 0.0,
            "revenue_impact": None,
            "roi_percentage": None,
            "payback_period_months": None,
            "net_benefit": 0.0
        }
    
    def get_roi_trends(
        self, 
        training_program_id: int, 
        months_back: int = 12
    ) -> List[Dict]:
        """Get ROI trends over time"""
        trends = []
        
        for month in range(months_back):
            end_date = datetime.now() - timedelta(days=month * 30)
            start_date = end_date - timedelta(days=30)
            
            # Calculate ROI for this month
            monthly_roi = self.calculate_training_roi(
                training_program_id, 
                calculation_period_months=1
            )
            
            trends.append({
                "month": end_date.strftime("%Y-%m"),
                "roi_percentage": monthly_roi["roi_percentage"],
                "revenue_impact": monthly_roi["revenue_impact"],
                "total_cost": monthly_roi["total_cost"]
            })
        
        return trends[::-1]  # Reverse to get chronological order