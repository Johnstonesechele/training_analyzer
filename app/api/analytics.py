from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.database import get_db
from app.analytics.roi_calculator import ROICalculator
from app.analytics.engagement_analyzer import EngagementAnalyzer
from app.reports.report_generator import ReportGenerator

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/roi/{training_program_id}")
def get_training_roi(
    training_program_id: int,
    calculation_period_months: int = Query(12, ge=1, le=60),
    db: Session = Depends(get_db)
):
    """Get ROI analysis for a specific training program"""
    try:
        roi_calculator = ROICalculator(db)
        roi_data = roi_calculator.calculate_training_roi(
            training_program_id, 
            calculation_period_months
        )
        return roi_data
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error calculating ROI")

@router.get("/roi/{training_program_id}/trends")
def get_roi_trends(
    training_program_id: int,
    months_back: int = Query(12, ge=1, le=24),
    db: Session = Depends(get_db)
):
    """Get ROI trends over time for a training program"""
    try:
        roi_calculator = ROICalculator(db)
        trends = roi_calculator.get_roi_trends(training_program_id, months_back)
        return {
            "training_program_id": training_program_id,
            "months_analyzed": months_back,
            "trends": trends
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error calculating ROI trends")

@router.get("/engagement/{training_program_id}")
def get_engagement_metrics(
    training_program_id: int,
    date_range_days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """Get engagement metrics for a specific training program"""
    try:
        engagement_analyzer = EngagementAnalyzer(db)
        engagement_data = engagement_analyzer.calculate_engagement_metrics(
            training_program_id, 
            date_range_days
        )
        return engagement_data
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error calculating engagement metrics")

@router.get("/engagement/departments/comparison")
def get_department_engagement_comparison(db: Session = Depends(get_db)):
    """Compare engagement metrics across departments"""
    try:
        engagement_analyzer = EngagementAnalyzer(db)
        comparison = engagement_analyzer.get_department_engagement_comparison()
        return {
            "comparison_type": "department_engagement",
            "generated_at": datetime.now().isoformat(),
            "departments": comparison
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error generating department comparison")

@router.get("/engagement/categories/comparison")
def get_category_engagement_comparison(db: Session = Depends(get_db)):
    """Compare engagement metrics across training categories"""
    try:
        engagement_analyzer = EngagementAnalyzer(db)
        comparison = engagement_analyzer.get_training_category_engagement()
        return {
            "comparison_type": "category_engagement",
            "generated_at": datetime.now().isoformat(),
            "categories": comparison
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error generating category comparison")

@router.get("/engagement/{training_program_id}/at-risk")
def get_at_risk_participants(training_program_id: int, db: Session = Depends(get_db)):
    """Identify participants at risk of dropping out"""
    try:
        engagement_analyzer = EngagementAnalyzer(db)
        at_risk = engagement_analyzer.identify_at_risk_participants(training_program_id)
        return {
            "training_program_id": training_program_id,
            "generated_at": datetime.now().isoformat(),
            "at_risk_count": len(at_risk),
            "at_risk_participants": at_risk
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error identifying at-risk participants")

@router.get("/dashboard/summary")
def get_dashboard_summary(db: Session = Depends(get_db)):
    """Get high-level dashboard summary statistics"""
    try:
        report_generator = ReportGenerator(db)
        summary = report_generator.generate_dashboard_summary()
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error generating dashboard summary")

@router.get("/reports/effectiveness/{training_program_id}")
def get_training_effectiveness_report(
    training_program_id: int,
    include_visualizations: bool = Query(True),
    db: Session = Depends(get_db)
):
    """Generate comprehensive training effectiveness report"""
    try:
        report_generator = ReportGenerator(db)
        report = report_generator.generate_training_effectiveness_report(
            training_program_id, 
            include_visualizations
        )
        return report
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error generating effectiveness report")

@router.post("/reports/performance-comparison")
def get_performance_comparison_report(
    employee_ids: List[int],
    training_program_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Generate performance comparison report for multiple employees"""
    try:
        if not employee_ids:
            raise HTTPException(status_code=400, detail="Employee IDs list cannot be empty")
        
        report_generator = ReportGenerator(db)
        report = report_generator.generate_performance_comparison_report(
            employee_ids, 
            training_program_id
        )
        return report
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error generating performance comparison report")

@router.get("/metrics/overall-roi")
def get_overall_roi(db: Session = Depends(get_db)):
    """Get overall ROI across all training programs"""
    try:
        report_generator = ReportGenerator(db)
        overall_roi = report_generator._calculate_overall_roi()
        
        return {
            "overall_roi_percentage": round(overall_roi, 2),
            "calculated_at": datetime.now().isoformat(),
            "description": "Overall ROI across all training programs"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error calculating overall ROI")

@router.get("/metrics/top-programs")
def get_top_performing_programs(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get top performing training programs"""
    try:
        report_generator = ReportGenerator(db)
        top_programs = report_generator._get_top_performing_programs(limit)
        
        return {
            "top_programs": top_programs,
            "limit": limit,
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error retrieving top programs")

@router.get("/trends/engagement")
def get_overall_engagement_trends(db: Session = Depends(get_db)):
    """Get overall engagement trends across all programs"""
    try:
        report_generator = ReportGenerator(db)
        trends = report_generator._get_overall_engagement_trends()
        
        return {
            "engagement_trends": trends,
            "generated_at": datetime.now().isoformat(),
            "description": "Weekly engagement trends across all training programs"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error retrieving engagement trends")