from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
import pandas as pd

from app.core.database import get_db
from app.services.analytics_service import AnalyticsService
from app.models.schemas import (
    PerformanceAnalytics, EngagementAnalytics, ROIAnalytics,
    DashboardMetrics, MetricResponse, MetricType
)
from app.models.models import (
    Employee, PerformanceRecord, EngagementSurvey,
    TrainingProgram, ROICalculation, TrainingMetrics
)

api_router = APIRouter()

# Performance Metrics Endpoints
@api_router.get("/metrics/performance", response_model=List[PerformanceAnalytics])
async def get_performance_metrics(
    department: Optional[str] = Query(None, description="Filter by department"),
    start_date: Optional[datetime] = Query(None, description="Start date for filtering"),
    end_date: Optional[datetime] = Query(None, description="End date for filtering"),
    db: Session = Depends(get_db)
):
    """Get employee performance metrics"""
    analytics_service = AnalyticsService(db)
    return analytics_service.get_performance_analytics(
        department=department,
        start_date=start_date,
        end_date=end_date
    )

@api_router.get("/metrics/performance/trends")
async def get_performance_trends(
    employee_id: Optional[int] = Query(None, description="Filter by employee ID"),
    department: Optional[str] = Query(None, description="Filter by department"),
    months: int = Query(12, description="Number of months to analyze"),
    db: Session = Depends(get_db)
):
    """Get performance trends over time"""
    analytics_service = AnalyticsService(db)
    return analytics_service.get_performance_trends(
        employee_id=employee_id,
        department=department,
        months=months
    )

# Engagement Metrics Endpoints
@api_router.get("/metrics/engagement", response_model=List[EngagementAnalytics])
async def get_engagement_metrics(
    department: Optional[str] = Query(None, description="Filter by department"),
    start_date: Optional[datetime] = Query(None, description="Start date for filtering"),
    end_date: Optional[datetime] = Query(None, description="End date for filtering"),
    db: Session = Depends(get_db)
):
    """Get employee engagement metrics"""
    analytics_service = AnalyticsService(db)
    return analytics_service.get_engagement_analytics(
        department=department,
        start_date=start_date,
        end_date=end_date
    )

@api_router.get("/metrics/engagement/trends")
async def get_engagement_trends(
    department: Optional[str] = Query(None, description="Filter by department"),
    months: int = Query(12, description="Number of months to analyze"),
    db: Session = Depends(get_db)
):
    """Get engagement trends over time"""
    analytics_service = AnalyticsService(db)
    return analytics_service.get_engagement_trends(
        department=department,
        months=months
    )

# ROI Metrics Endpoints
@api_router.get("/metrics/roi", response_model=List[ROIAnalytics])
async def get_roi_metrics(
    training_program_id: Optional[int] = Query(None, description="Filter by training program ID"),
    start_date: Optional[datetime] = Query(None, description="Start date for filtering"),
    end_date: Optional[datetime] = Query(None, description="End date for filtering"),
    db: Session = Depends(get_db)
):
    """Get ROI metrics for training programs"""
    analytics_service = AnalyticsService(db)
    return analytics_service.get_roi_analytics(
        training_program_id=training_program_id,
        start_date=start_date,
        end_date=end_date
    )

@api_router.post("/metrics/roi/calculate")
async def calculate_roi(
    training_program_id: int,
    cost_data: dict,
    benefit_data: dict,
    db: Session = Depends(get_db)
):
    """Calculate ROI for a training program"""
    analytics_service = AnalyticsService(db)
    roi_calculation = analytics_service.calculate_roi(
        training_program_id=training_program_id,
        cost_data=cost_data,
        benefit_data=benefit_data
    )
    return {
        "success": True,
        "roi_percentage": roi_calculation.roi_percentage,
        "payback_period_months": roi_calculation.payback_period_months,
        "net_present_value": roi_calculation.net_present_value
    }

# Dashboard Metrics Endpoint
@api_router.get("/dashboard/metrics", response_model=DashboardMetrics)
async def get_dashboard_metrics(db: Session = Depends(get_db)):
    """Get overall dashboard metrics"""
    analytics_service = AnalyticsService(db)
    return analytics_service.get_dashboard_metrics()

# Data Collection Endpoints
@api_router.post("/data/collect/performance")
async def collect_performance_data(
    employee_id: int,
    productivity_score: float,
    quality_score: float,
    efficiency_score: float,
    teamwork_score: float,
    overall_score: float,
    period_start: datetime,
    period_end: datetime,
    notes: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Collect performance data for an employee"""
    
    # Validate scores
    for score in [productivity_score, quality_score, efficiency_score, teamwork_score, overall_score]:
        if not 0 <= score <= 100:
            raise HTTPException(status_code=400, detail="Scores must be between 0 and 100")
    
    performance_record = PerformanceRecord(
        employee_id=employee_id,
        productivity_score=productivity_score,
        quality_score=quality_score,
        efficiency_score=efficiency_score,
        teamwork_score=teamwork_score,
        overall_score=overall_score,
        period_start=period_start,
        period_end=period_end,
        notes=notes
    )
    
    db.add(performance_record)
    db.commit()
    db.refresh(performance_record)
    
    return {"success": True, "record_id": performance_record.id}

@api_router.post("/data/collect/engagement")
async def collect_engagement_data(
    employee_id: int,
    job_satisfaction: int,
    training_satisfaction: int,
    career_growth_satisfaction: int,
    work_life_balance: int,
    team_collaboration: int,
    overall_engagement: int,
    comments: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Collect engagement survey data for an employee"""
    
    # Validate ratings
    for rating in [job_satisfaction, training_satisfaction, career_growth_satisfaction, 
                   work_life_balance, team_collaboration, overall_engagement]:
        if not 1 <= rating <= 10:
            raise HTTPException(status_code=400, detail="Ratings must be between 1 and 10")
    
    engagement_survey = EngagementSurvey(
        employee_id=employee_id,
        job_satisfaction=job_satisfaction,
        training_satisfaction=training_satisfaction,
        career_growth_satisfaction=career_growth_satisfaction,
        work_life_balance=work_life_balance,
        team_collaboration=team_collaboration,
        overall_engagement=overall_engagement,
        comments=comments
    )
    
    db.add(engagement_survey)
    db.commit()
    db.refresh(engagement_survey)
    
    return {"success": True, "survey_id": engagement_survey.id}

@api_router.post("/data/collect/training-metrics")
async def collect_training_metrics(
    training_program_id: int,
    completion_rate: float,
    average_score: float,
    satisfaction_rating: float,
    knowledge_retention_rate: float,
    skill_improvement_rate: float,
    participant_count: int,
    db: Session = Depends(get_db)
):
    """Collect training metrics data"""
    
    # Validate percentages
    for rate in [completion_rate, average_score, satisfaction_rating, 
                 knowledge_retention_rate, skill_improvement_rate]:
        if not 0 <= rate <= 100:
            raise HTTPException(status_code=400, detail="Percentages must be between 0 and 100")
    
    training_metrics = TrainingMetrics(
        training_program_id=training_program_id,
        completion_rate=completion_rate,
        average_score=average_score,
        satisfaction_rating=satisfaction_rating,
        knowledge_retention_rate=knowledge_retention_rate,
        skill_improvement_rate=skill_improvement_rate,
        participant_count=participant_count
    )
    
    db.add(training_metrics)
    db.commit()
    db.refresh(training_metrics)
    
    return {"success": True, "metrics_id": training_metrics.id}

# Reporting Endpoints
@api_router.get("/reports/generate")
async def generate_report(
    report_type: MetricType,
    department: Optional[str] = Query(None, description="Filter by department"),
    start_date: Optional[datetime] = Query(None, description="Start date"),
    end_date: Optional[datetime] = Query(None, description="End date"),
    format: str = Query("json", description="Report format (json, csv, pdf)"),
    db: Session = Depends(get_db)
):
    """Generate comprehensive reports"""
    analytics_service = AnalyticsService(db)
    
    if report_type == MetricType.PERFORMANCE:
        data = analytics_service.get_performance_analytics(
            department=department,
            start_date=start_date,
            end_date=end_date
        )
    elif report_type == MetricType.ENGAGEMENT:
        data = analytics_service.get_engagement_analytics(
            department=department,
            start_date=start_date,
            end_date=end_date
        )
    elif report_type == MetricType.ROI:
        data = analytics_service.get_roi_analytics(
            start_date=start_date,
            end_date=end_date
        )
    else:
        raise HTTPException(status_code=400, detail="Invalid report type")
    
    if format == "csv":
        # Convert to CSV
        df = pd.DataFrame([item.dict() for item in data])
        csv_data = df.to_csv(index=False)
        return {"success": True, "format": "csv", "data": csv_data}
    else:
        return {
            "success": True,
            "format": "json",
            "data": [item.dict() for item in data],
            "total_count": len(data),
            "filters_applied": {
                "department": department,
                "start_date": start_date,
                "end_date": end_date
            }
        }

# Employee Management Endpoints
@api_router.get("/employees")
async def get_employees(
    department: Optional[str] = Query(None, description="Filter by department"),
    db: Session = Depends(get_db)
):
    """Get all employees"""
    query = db.query(Employee)
    if department:
        query = query.filter(Employee.department == department)
    
    employees = query.all()
    return [{
        "id": emp.id,
        "employee_id": emp.employee_id,
        "name": f"{emp.first_name} {emp.last_name}",
        "email": emp.email,
        "department": emp.department,
        "position": emp.position,
        "hire_date": emp.hire_date
    } for emp in employees]

@api_router.get("/training-programs")
async def get_training_programs(
    active_only: bool = Query(True, description="Show only active programs"),
    db: Session = Depends(get_db)
):
    """Get all training programs"""
    query = db.query(TrainingProgram)
    if active_only:
        query = query.filter(TrainingProgram.is_active == True)
    
    programs = query.all()
    return [{
        "id": prog.id,
        "name": prog.name,
        "description": prog.description,
        "category": prog.category,
        "duration_hours": prog.duration_hours,
        "cost_per_participant": prog.cost_per_participant,
        "is_active": prog.is_active
    } for prog in programs]