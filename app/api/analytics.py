from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
from app.models.database import get_db
from app.analytics.report_generator import ReportGenerator
from app.schemas.analytics import AnalyticsResponse

router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("/comprehensive-report", response_model=AnalyticsResponse)
def get_comprehensive_report(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Generate a comprehensive training effectiveness report"""
    generator = ReportGenerator(db)
    return generator.generate_comprehensive_report(start_date, end_date)


@router.get("/executive-summary")
def get_executive_summary(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Generate an executive summary report"""
    generator = ReportGenerator(db)
    return generator.generate_executive_summary(start_date, end_date)


@router.get("/department-report/{department}")
def get_department_report(
    department: str,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Generate a department-specific report"""
    generator = ReportGenerator(db)
    return generator.generate_department_report(department, start_date, end_date)


@router.get("/training-program-report/{program_id}")
def get_training_program_report(
    program_id: int,
    db: Session = Depends(get_db)
):
    """Generate a specific training program report"""
    generator = ReportGenerator(db)
    return generator.generate_training_program_report(program_id)


@router.get("/roi-analysis")
def get_roi_analysis(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get ROI analysis"""
    from app.analytics.roi_analyzer import ROIAnalyzer
    
    analyzer = ROIAnalyzer(db)
    roi_analysis = analyzer.calculate_roi_metrics(start_date, end_date)
    
    return {
        "roi_analysis": roi_analysis,
        "roi_by_department": analyzer.get_roi_by_department(),
        "roi_by_training_type": analyzer.get_roi_by_training_type()
    }


@router.get("/performance-analysis")
def get_performance_analysis(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get performance analysis"""
    from app.analytics.performance_analyzer import PerformanceAnalyzer
    
    analyzer = PerformanceAnalyzer(db)
    performance_analysis = analyzer.calculate_performance_metrics(start_date, end_date)
    
    return {
        "performance_analysis": performance_analysis,
        "department_performance": performance_analysis.department_performance,
        "training_type_effectiveness": performance_analysis.training_type_effectiveness
    }


@router.get("/engagement-analysis")
def get_engagement_analysis(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get engagement analysis"""
    from app.analytics.engagement_analyzer import EngagementAnalyzer
    
    analyzer = EngagementAnalyzer(db)
    engagement_analysis = analyzer.calculate_engagement_metrics(start_date, end_date)
    
    return {
        "engagement_analysis": engagement_analysis,
        "department_engagement": engagement_analysis.department_engagement,
        "training_type_engagement": engagement_analysis.training_type_engagement
    }


@router.get("/dashboard-metrics")
def get_dashboard_metrics(db: Session = Depends(get_db)):
    """Get key metrics for dashboard display"""
    from app.models import Employee, TrainingProgram, Performance, Engagement, ROIMetrics
    
    total_employees = db.query(Employee).count()
    total_programs = db.query(TrainingProgram).count()
    total_performance_records = db.query(Performance).count()
    total_engagement_records = db.query(Engagement).count()
    total_roi_records = db.query(ROIMetrics).count()
    
    # Calculate recent activity (last 30 days)
    from datetime import datetime, timedelta
    thirty_days_ago = datetime.now() - timedelta(days=30)
    
    recent_performance = db.query(Performance).filter(
        Performance.assessment_date >= thirty_days_ago
    ).count()
    
    recent_engagement = db.query(Engagement).filter(
        Engagement.assessment_date >= thirty_days_ago
    ).count()
    
    return {
        "total_employees": total_employees,
        "total_training_programs": total_programs,
        "total_performance_records": total_performance_records,
        "total_engagement_records": total_engagement_records,
        "total_roi_records": total_roi_records,
        "recent_performance_assessments": recent_performance,
        "recent_engagement_assessments": recent_engagement,
        "data_completeness": {
            "employees_with_performance": db.query(Performance.employee_id).distinct().count(),
            "employees_with_engagement": db.query(Engagement.employee_id).distinct().count(),
            "programs_with_roi": db.query(ROIMetrics.training_program_id).distinct().count()
        }
    }