from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.database import get_db
from app.models import schemas
from app.models.database_models import (
    Assessment, PerformanceMetric, TrainingEnrollment, TrainingROI, EngagementMetric
)

router = APIRouter(prefix="/data", tags=["data-collection"])

# Assessment endpoints
@router.post("/assessments/", response_model=schemas.Assessment)
def create_assessment(assessment: schemas.AssessmentCreate, db: Session = Depends(get_db)):
    """Create a new assessment record"""
    db_assessment = Assessment(**assessment.dict())
    db.add(db_assessment)
    db.commit()
    db.refresh(db_assessment)
    return db_assessment

@router.get("/assessments/", response_model=List[schemas.Assessment])
def get_assessments(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    employee_id: Optional[int] = None,
    training_program_id: Optional[int] = None,
    assessment_type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get assessments with optional filtering"""
    query = db.query(Assessment)
    
    if employee_id:
        query = query.filter(Assessment.employee_id == employee_id)
    
    if training_program_id:
        query = query.filter(Assessment.training_program_id == training_program_id)
    
    if assessment_type:
        query = query.filter(Assessment.assessment_type == assessment_type)
    
    assessments = query.offset(skip).limit(limit).all()
    return assessments

@router.get("/assessments/{assessment_id}", response_model=schemas.Assessment)
def get_assessment(assessment_id: int, db: Session = Depends(get_db)):
    """Get a specific assessment"""
    assessment = db.query(Assessment).filter(Assessment.id == assessment_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")
    return assessment

@router.put("/assessments/{assessment_id}", response_model=schemas.Assessment)
def update_assessment(
    assessment_id: int,
    assessment_update: schemas.AssessmentUpdate,
    db: Session = Depends(get_db)
):
    """Update an assessment"""
    assessment = db.query(Assessment).filter(Assessment.id == assessment_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")
    
    update_data = assessment_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(assessment, field, value)
    
    db.commit()
    db.refresh(assessment)
    return assessment

# Performance Metrics endpoints
@router.post("/performance-metrics/", response_model=schemas.PerformanceMetric)
def create_performance_metric(metric: schemas.PerformanceMetricCreate, db: Session = Depends(get_db)):
    """Create a new performance metric record"""
    db_metric = PerformanceMetric(**metric.dict())
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    return db_metric

@router.get("/performance-metrics/", response_model=List[schemas.PerformanceMetric])
def get_performance_metrics(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    employee_id: Optional[int] = None,
    metric_name: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get performance metrics with optional filtering"""
    query = db.query(PerformanceMetric)
    
    if employee_id:
        query = query.filter(PerformanceMetric.employee_id == employee_id)
    
    if metric_name:
        query = query.filter(PerformanceMetric.metric_name.ilike(f"%{metric_name}%"))
    
    metrics = query.order_by(PerformanceMetric.measurement_date.desc()).offset(skip).limit(limit).all()
    return metrics

@router.get("/performance-metrics/{metric_id}", response_model=schemas.PerformanceMetric)
def get_performance_metric(metric_id: int, db: Session = Depends(get_db)):
    """Get a specific performance metric"""
    metric = db.query(PerformanceMetric).filter(PerformanceMetric.id == metric_id).first()
    if not metric:
        raise HTTPException(status_code=404, detail="Performance metric not found")
    return metric

@router.put("/performance-metrics/{metric_id}", response_model=schemas.PerformanceMetric)
def update_performance_metric(
    metric_id: int,
    metric_update: schemas.PerformanceMetricUpdate,
    db: Session = Depends(get_db)
):
    """Update a performance metric"""
    metric = db.query(PerformanceMetric).filter(PerformanceMetric.id == metric_id).first()
    if not metric:
        raise HTTPException(status_code=404, detail="Performance metric not found")
    
    update_data = metric_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(metric, field, value)
    
    db.commit()
    db.refresh(metric)
    return metric

# Training Enrollment updates
@router.put("/enrollments/{enrollment_id}", response_model=schemas.TrainingEnrollment)
def update_training_enrollment(
    enrollment_id: int,
    enrollment_update: schemas.TrainingEnrollmentUpdate,
    db: Session = Depends(get_db)
):
    """Update training enrollment data (progress, completion, satisfaction, etc.)"""
    enrollment = db.query(TrainingEnrollment).filter(TrainingEnrollment.id == enrollment_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Training enrollment not found")
    
    update_data = enrollment_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(enrollment, field, value)
    
    enrollment.updated_at = datetime.now()
    db.commit()
    db.refresh(enrollment)
    return enrollment

@router.get("/enrollments/{enrollment_id}", response_model=schemas.TrainingEnrollment)
def get_training_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    """Get a specific training enrollment"""
    enrollment = db.query(TrainingEnrollment).filter(TrainingEnrollment.id == enrollment_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Training enrollment not found")
    return enrollment

# ROI Data endpoints
@router.post("/roi/", response_model=schemas.TrainingROI)
def create_roi_record(roi: schemas.TrainingROICreate, db: Session = Depends(get_db)):
    """Create a new ROI calculation record"""
    db_roi = TrainingROI(**roi.dict())
    db.add(db_roi)
    db.commit()
    db.refresh(db_roi)
    return db_roi

@router.get("/roi/", response_model=List[schemas.TrainingROI])
def get_roi_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    training_program_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Get ROI records with optional filtering"""
    query = db.query(TrainingROI)
    
    if training_program_id:
        query = query.filter(TrainingROI.training_program_id == training_program_id)
    
    roi_records = query.order_by(TrainingROI.calculation_date.desc()).offset(skip).limit(limit).all()
    return roi_records

# Engagement Metrics endpoints
@router.post("/engagement-metrics/", response_model=schemas.EngagementMetric)
def create_engagement_metric(metric: schemas.EngagementMetricCreate, db: Session = Depends(get_db)):
    """Create a new engagement metric record"""
    db_metric = EngagementMetric(**metric.dict())
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    return db_metric

@router.get("/engagement-metrics/", response_model=List[schemas.EngagementMetric])
def get_engagement_metrics(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    training_program_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Get engagement metrics with optional filtering"""
    query = db.query(EngagementMetric)
    
    if training_program_id:
        query = query.filter(EngagementMetric.training_program_id == training_program_id)
    
    metrics = query.order_by(EngagementMetric.metric_date.desc()).offset(skip).limit(limit).all()
    return metrics

# Batch data collection endpoints
@router.post("/batch/assessments")
def create_batch_assessments(assessments: List[schemas.AssessmentCreate], db: Session = Depends(get_db)):
    """Create multiple assessment records in batch"""
    db_assessments = []
    
    for assessment_data in assessments:
        db_assessment = Assessment(**assessment_data.dict())
        db_assessments.append(db_assessment)
    
    db.add_all(db_assessments)
    db.commit()
    
    return {
        "message": f"Successfully created {len(db_assessments)} assessment records",
        "count": len(db_assessments)
    }

@router.post("/batch/performance-metrics")
def create_batch_performance_metrics(
    metrics: List[schemas.PerformanceMetricCreate], 
    db: Session = Depends(get_db)
):
    """Create multiple performance metric records in batch"""
    db_metrics = []
    
    for metric_data in metrics:
        db_metric = PerformanceMetric(**metric_data.dict())
        db_metrics.append(db_metric)
    
    db.add_all(db_metrics)
    db.commit()
    
    return {
        "message": f"Successfully created {len(db_metrics)} performance metric records",
        "count": len(db_metrics)
    }

# Data validation and cleanup endpoints
@router.get("/validation/assessments/{training_program_id}")
def validate_assessment_data(training_program_id: int, db: Session = Depends(get_db)):
    """Validate assessment data completeness for a training program"""
    # Get all enrollments for the program
    enrollments = db.query(TrainingEnrollment).filter(
        TrainingEnrollment.training_program_id == training_program_id
    ).all()
    
    validation_results = {
        "training_program_id": training_program_id,
        "total_enrollments": len(enrollments),
        "missing_pre_assessments": [],
        "missing_post_assessments": [],
        "validation_summary": {}
    }
    
    for enrollment in enrollments:
        employee_id = enrollment.employee_id
        
        # Check for pre-training assessment
        pre_assessment = db.query(Assessment).filter(
            Assessment.employee_id == employee_id,
            Assessment.training_program_id == training_program_id,
            Assessment.assessment_type == "pre_training"
        ).first()
        
        if not pre_assessment:
            validation_results["missing_pre_assessments"].append({
                "employee_id": employee_id,
                "enrollment_id": enrollment.id
            })
        
        # Check for post-training assessment (only for completed enrollments)
        if enrollment.completion_status == "completed":
            post_assessment = db.query(Assessment).filter(
                Assessment.employee_id == employee_id,
                Assessment.training_program_id == training_program_id,
                Assessment.assessment_type == "post_training"
            ).first()
            
            if not post_assessment:
                validation_results["missing_post_assessments"].append({
                    "employee_id": employee_id,
                    "enrollment_id": enrollment.id
                })
    
    validation_results["validation_summary"] = {
        "pre_assessment_completion_rate": (
            (len(enrollments) - len(validation_results["missing_pre_assessments"])) / len(enrollments) * 100
        ) if enrollments else 0,
        "post_assessment_completion_rate": (
            (len([e for e in enrollments if e.completion_status == "completed"]) - 
             len(validation_results["missing_post_assessments"])) / 
            len([e for e in enrollments if e.completion_status == "completed"]) * 100
        ) if [e for e in enrollments if e.completion_status == "completed"] else 0
    }
    
    return validation_results

@router.get("/summary/collection-status")
def get_data_collection_summary(db: Session = Depends(get_db)):
    """Get summary of data collection status across all training programs"""
    total_assessments = db.query(Assessment).count()
    total_performance_metrics = db.query(PerformanceMetric).count()
    total_enrollments = db.query(TrainingEnrollment).count()
    
    # Recent data collection activity (last 30 days)
    thirty_days_ago = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    thirty_days_ago = thirty_days_ago.replace(day=1)  # Start of current month
    
    recent_assessments = db.query(Assessment).filter(
        Assessment.created_at >= thirty_days_ago
    ).count()
    
    recent_metrics = db.query(PerformanceMetric).filter(
        PerformanceMetric.created_at >= thirty_days_ago
    ).count()
    
    return {
        "total_data_points": {
            "assessments": total_assessments,
            "performance_metrics": total_performance_metrics,
            "enrollments": total_enrollments
        },
        "recent_activity": {
            "assessments_this_month": recent_assessments,
            "performance_metrics_this_month": recent_metrics,
            "period": "current_month"
        },
        "generated_at": datetime.now().isoformat()
    }