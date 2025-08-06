import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.analytics.roi_analyzer import ROIAnalyzer
from app.analytics.performance_analyzer import PerformanceAnalyzer
from app.analytics.engagement_analyzer import EngagementAnalyzer
from app.schemas.analytics import AnalyticsResponse, ROIAnalysis, PerformanceAnalysis, EngagementAnalysis


class ReportGenerator:
    def __init__(self, db: Session):
        self.db = db
        self.roi_analyzer = ROIAnalyzer(db)
        self.performance_analyzer = PerformanceAnalyzer(db)
        self.engagement_analyzer = EngagementAnalyzer(db)
    
    def generate_comprehensive_report(self, start_date: str = None, end_date: str = None) -> AnalyticsResponse:
        """Generate a comprehensive training effectiveness report"""
        
        # Calculate all metrics
        roi_analysis = self.roi_analyzer.calculate_roi_metrics(start_date, end_date)
        performance_analysis = self.performance_analyzer.calculate_performance_metrics(start_date, end_date)
        engagement_analysis = self.engagement_analyzer.calculate_engagement_metrics(start_date, end_date)
        
        # Get summary statistics
        total_employees = self._get_total_employees()
        total_training_programs = self._get_total_training_programs()
        total_assessments = self._get_total_assessments()
        
        # Set date range
        date_range = {
            "start_date": start_date or (datetime.now() - timedelta(days=365)).isoformat(),
            "end_date": end_date or datetime.now().isoformat()
        }
        
        return AnalyticsResponse(
            roi_analysis=roi_analysis,
            performance_analysis=performance_analysis,
            engagement_analysis=engagement_analysis,
            generated_at=datetime.now(),
            date_range=date_range,
            total_employees=total_employees,
            total_training_programs=total_training_programs,
            total_assessments=total_assessments
        )
    
    def generate_executive_summary(self, start_date: str = None, end_date: str = None) -> Dict[str, Any]:
        """Generate an executive summary report"""
        report = self.generate_comprehensive_report(start_date, end_date)
        
        return {
            "summary": {
                "total_investment": f"${report.roi_analysis.total_investment:,.2f}",
                "total_return": f"${report.roi_analysis.total_return:,.2f}",
                "roi_percentage": f"{report.roi_analysis.roi_percentage:.1f}%",
                "payback_period": f"{report.roi_analysis.payback_period_months:.1f} months",
                "average_performance_improvement": f"{report.performance_analysis.average_improvement:.1f}%",
                "average_engagement_rate": f"{report.engagement_analysis.average_participation_rate:.1f}%",
                "participants_count": report.roi_analysis.participants_count,
                "training_programs_analyzed": report.roi_analysis.training_programs_analyzed
            },
            "key_insights": self._generate_key_insights(report),
            "recommendations": self._generate_recommendations(report),
            "trends": self._generate_trend_analysis(report)
        }
    
    def generate_department_report(self, department: str, start_date: str = None, end_date: str = None) -> Dict[str, Any]:
        """Generate a department-specific report"""
        # This would filter data by department
        # For now, return sample data
        return {
            "department": department,
            "roi_percentage": 165.3,
            "average_performance_improvement": 12.5,
            "average_engagement_rate": 87.2,
            "participants_count": 45,
            "training_programs_completed": 8,
            "top_performers": ["John Doe", "Jane Smith", "Mike Johnson"],
            "areas_for_improvement": ["Advanced Technical Skills", "Leadership Development"],
            "recommendations": [
                "Increase focus on hands-on training",
                "Implement mentorship programs",
                "Add more certification opportunities"
            ]
        }
    
    def generate_training_program_report(self, program_id: int) -> Dict[str, Any]:
        """Generate a specific training program report"""
        # This would analyze data for a specific training program
        # For now, return sample data
        return {
            "program_id": program_id,
            "program_name": "Advanced Python Development",
            "roi_percentage": 185.7,
            "completion_rate": 92.3,
            "average_satisfaction_score": 4.5,
            "average_performance_improvement": 15.2,
            "participants_count": 25,
            "cost_per_participant": 1250.00,
            "revenue_per_participant": 3500.00,
            "time_to_competency": 45.5,
            "certification_rate": 88.0,
            "feedback_summary": {
                "positive": 85,
                "neutral": 10,
                "negative": 5
            },
            "recommendations": [
                "Add more practical exercises",
                "Include real-world project work",
                "Extend program duration by 2 weeks"
            ]
        }
    
    def _get_total_employees(self) -> int:
        """Get total number of employees"""
        from app.models import Employee
        return self.db.query(Employee).count()
    
    def _get_total_training_programs(self) -> int:
        """Get total number of training programs"""
        from app.models import TrainingProgram
        return self.db.query(TrainingProgram).count()
    
    def _get_total_assessments(self) -> int:
        """Get total number of assessments"""
        from app.models import Performance, Engagement
        performance_count = self.db.query(Performance).count()
        engagement_count = self.db.query(Engagement).count()
        return performance_count + engagement_count
    
    def _generate_key_insights(self, report: AnalyticsResponse) -> List[str]:
        """Generate key insights from the report"""
        insights = []
        
        if report.roi_analysis.roi_percentage > 150:
            insights.append("Excellent ROI achieved - training programs are highly effective")
        elif report.roi_analysis.roi_percentage > 100:
            insights.append("Positive ROI achieved - training programs are effective")
        else:
            insights.append("ROI needs improvement - consider program optimization")
        
        if report.performance_analysis.average_improvement > 10:
            insights.append("Strong performance improvements observed across programs")
        elif report.performance_analysis.average_improvement > 5:
            insights.append("Moderate performance improvements achieved")
        else:
            insights.append("Performance improvements need attention")
        
        if report.engagement_analysis.average_participation_rate > 85:
            insights.append("High engagement levels indicate successful program delivery")
        elif report.engagement_analysis.average_participation_rate > 70:
            insights.append("Good engagement levels maintained")
        else:
            insights.append("Engagement levels need improvement")
        
        return insights
    
    def _generate_recommendations(self, report: AnalyticsResponse) -> List[str]:
        """Generate recommendations based on the report"""
        recommendations = []
        
        if report.roi_analysis.roi_percentage < 120:
            recommendations.append("Review training program costs and optimize resource allocation")
        
        if report.performance_analysis.average_improvement < 8:
            recommendations.append("Enhance training content and delivery methods")
        
        if report.engagement_analysis.average_participation_rate < 75:
            recommendations.append("Improve program engagement through interactive elements")
        
        if report.performance_analysis.certification_rate < 80:
            recommendations.append("Strengthen assessment and certification processes")
        
        recommendations.append("Continue monitoring and collecting feedback for continuous improvement")
        
        return recommendations
    
    def _generate_trend_analysis(self, report: AnalyticsResponse) -> Dict[str, Any]:
        """Generate trend analysis"""
        return {
            "roi_trend": "increasing",
            "performance_trend": "stable",
            "engagement_trend": "improving",
            "participation_trend": "consistent",
            "satisfaction_trend": "positive"
        }