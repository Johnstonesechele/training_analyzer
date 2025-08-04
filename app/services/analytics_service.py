import pandas as pd
import numpy as np
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from app.models.models import (
    Employee, PerformanceRecord, EngagementSurvey, 
    TrainingProgram, ROICalculation, TrainingMetrics
)
from app.models.schemas import (
    PerformanceAnalytics, EngagementAnalytics, 
    ROIAnalytics, DashboardMetrics
)

class AnalyticsService:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_performance_analytics(self, 
                                 department: Optional[str] = None,
                                 start_date: Optional[datetime] = None,
                                 end_date: Optional[datetime] = None) -> List[PerformanceAnalytics]:
        """Get performance analytics for employees"""
        
        query = self.db.query(Employee, PerformanceRecord).join(PerformanceRecord)
        
        if department:
            query = query.filter(Employee.department == department)
        
        if start_date:
            query = query.filter(PerformanceRecord.period_start >= start_date)
        
        if end_date:
            query = query.filter(PerformanceRecord.period_end <= end_date)
        
        results = query.all()
        
        analytics = []
        for employee, record in results:
            # Calculate trend (last 6 months)
            trend_query = self.db.query(PerformanceRecord.overall_score)\
                .filter(PerformanceRecord.employee_id == employee.id)\
                .order_by(PerformanceRecord.period_start.desc())\
                .limit(6)
            
            trend_scores = [score[0] for score in trend_query.all()]
            trend_scores.reverse()
            
            # Calculate improvement rate
            if len(trend_scores) >= 2:
                improvement_rate = ((trend_scores[-1] - trend_scores[0]) / trend_scores[0]) * 100
            else:
                improvement_rate = 0.0
            
            analytics.append(PerformanceAnalytics(
                employee_id=employee.id,
                employee_name=f"{employee.first_name} {employee.last_name}",
                department=employee.department,
                average_performance=record.overall_score,
                performance_trend=trend_scores,
                improvement_rate=improvement_rate,
                last_assessment_date=record.period_end
            ))
        
        return analytics
    
    def get_engagement_analytics(self,
                                department: Optional[str] = None,
                                start_date: Optional[datetime] = None,
                                end_date: Optional[datetime] = None) -> List[EngagementAnalytics]:
        """Get engagement analytics for employees"""
        
        query = self.db.query(Employee, EngagementSurvey).join(EngagementSurvey)
        
        if department:
            query = query.filter(Employee.department == department)
        
        if start_date:
            query = query.filter(EngagementSurvey.survey_date >= start_date)
        
        if end_date:
            query = query.filter(EngagementSurvey.survey_date <= end_date)
        
        results = query.all()
        
        analytics = []
        for employee, survey in results:
            # Calculate trend (last 6 surveys)
            trend_query = self.db.query(EngagementSurvey.overall_engagement)\
                .filter(EngagementSurvey.employee_id == employee.id)\
                .order_by(EngagementSurvey.survey_date.desc())\
                .limit(6)
            
            trend_scores = [score[0] for score in trend_query.all()]
            trend_scores.reverse()
            
            # Count total surveys
            survey_count = self.db.query(EngagementSurvey)\
                .filter(EngagementSurvey.employee_id == employee.id)\
                .count()
            
            analytics.append(EngagementAnalytics(
                employee_id=employee.id,
                employee_name=f"{employee.first_name} {employee.last_name}",
                department=employee.department,
                overall_engagement=survey.overall_engagement,
                engagement_trend=trend_scores,
                survey_count=survey_count,
                last_survey_date=survey.survey_date
            ))
        
        return analytics
    
    def get_roi_analytics(self,
                          training_program_id: Optional[int] = None,
                          start_date: Optional[datetime] = None,
                          end_date: Optional[datetime] = None) -> List[ROIAnalytics]:
        """Get ROI analytics for training programs"""
        
        query = self.db.query(TrainingProgram, ROICalculation).join(ROICalculation)
        
        if training_program_id:
            query = query.filter(TrainingProgram.id == training_program_id)
        
        if start_date:
            query = query.filter(ROICalculation.calculation_date >= start_date)
        
        if end_date:
            query = query.filter(ROICalculation.calculation_date <= end_date)
        
        results = query.all()
        
        analytics = []
        for program, roi in results:
            analytics.append(ROIAnalytics(
                training_program_id=program.id,
                program_name=program.name,
                total_investment=roi.total_cost,
                total_return=roi.total_benefits,
                roi_percentage=roi.roi_percentage,
                payback_period=roi.payback_period_months,
                net_present_value=roi.net_present_value,
                calculation_date=roi.calculation_date
            ))
        
        return analytics
    
    def get_dashboard_metrics(self) -> DashboardMetrics:
        """Get overall dashboard metrics"""
        
        # Total employees
        total_employees = self.db.query(Employee).count()
        
        # Active training programs
        active_programs = self.db.query(TrainingProgram)\
            .filter(TrainingProgram.is_active == True)\
            .count()
        
        # Average performance score
        avg_performance = self.db.query(func.avg(PerformanceRecord.overall_score))\
            .scalar() or 0.0
        
        # Average engagement score
        avg_engagement = self.db.query(func.avg(EngagementSurvey.overall_engagement))\
            .scalar() or 0.0
        
        # Total ROI percentage
        total_roi = self.db.query(func.avg(ROICalculation.roi_percentage))\
            .scalar() or 0.0
        
        # Completion rate
        total_enrollments = self.db.query(func.count(TrainingProgram.id))\
            .scalar() or 0
        
        completed_enrollments = self.db.query(func.count(TrainingProgram.id))\
            .filter(TrainingProgram.is_active == True)\
            .scalar() or 0
        
        completion_rate = (completed_enrollments / total_enrollments * 100) if total_enrollments > 0 else 0
        
        return DashboardMetrics(
            total_employees=total_employees,
            active_training_programs=active_programs,
            average_performance_score=float(avg_performance),
            average_engagement_score=float(avg_engagement),
            total_roi_percentage=float(total_roi),
            completion_rate=float(completion_rate)
        )
    
    def calculate_roi(self, training_program_id: int, 
                     cost_data: Dict, 
                     benefit_data: Dict) -> ROICalculation:
        """Calculate ROI for a training program"""
        
        total_cost = cost_data.get('total_cost', 0)
        total_benefits = benefit_data.get('total_benefits', 0)
        
        # Calculate ROI percentage
        roi_percentage = ((total_benefits - total_cost) / total_cost * 100) if total_cost > 0 else 0
        
        # Calculate payback period (simplified)
        monthly_benefit = total_benefits / 12  # Assuming benefits are annual
        payback_period = total_cost / monthly_benefit if monthly_benefit > 0 else 0
        
        # Calculate NPV (simplified with 10% discount rate)
        discount_rate = 0.10
        npv = total_benefits / (1 + discount_rate) - total_cost
        
        roi_calculation = ROICalculation(
            training_program_id=training_program_id,
            total_cost=total_cost,
            total_benefits=total_benefits,
            roi_percentage=roi_percentage,
            payback_period_months=payback_period,
            net_present_value=npv,
            assumptions="Standard ROI calculation with 10% discount rate"
        )
        
        self.db.add(roi_calculation)
        self.db.commit()
        self.db.refresh(roi_calculation)
        
        return roi_calculation
    
    def get_performance_trends(self, 
                              employee_id: Optional[int] = None,
                              department: Optional[str] = None,
                              months: int = 12) -> Dict:
        """Get performance trends over time"""
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=months * 30)
        
        query = self.db.query(
            func.date_trunc('month', PerformanceRecord.period_start).label('month'),
            func.avg(PerformanceRecord.overall_score).label('avg_score')
        ).filter(
            PerformanceRecord.period_start >= start_date,
            PerformanceRecord.period_start <= end_date
        )
        
        if employee_id:
            query = query.filter(PerformanceRecord.employee_id == employee_id)
        
        if department:
            query = query.join(Employee).filter(Employee.department == department)
        
        results = query.group_by(func.date_trunc('month', PerformanceRecord.period_start))\
            .order_by(func.date_trunc('month', PerformanceRecord.period_start))\
            .all()
        
        return {
            'labels': [str(result.month)[:7] for result in results],
            'data': [float(result.avg_score) for result in results]
        }
    
    def get_engagement_trends(self,
                             department: Optional[str] = None,
                             months: int = 12) -> Dict:
        """Get engagement trends over time"""
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=months * 30)
        
        query = self.db.query(
            func.date_trunc('month', EngagementSurvey.survey_date).label('month'),
            func.avg(EngagementSurvey.overall_engagement).label('avg_engagement')
        ).filter(
            EngagementSurvey.survey_date >= start_date,
            EngagementSurvey.survey_date <= end_date
        )
        
        if department:
            query = query.join(Employee).filter(Employee.department == department)
        
        results = query.group_by(func.date_trunc('month', EngagementSurvey.survey_date))\
            .order_by(func.date_trunc('month', EngagementSurvey.survey_date))\
            .all()
        
        return {
            'labels': [str(result.month)[:7] for result in results],
            'data': [float(result.avg_engagement) for result in results]
        }