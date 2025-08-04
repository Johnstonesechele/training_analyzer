from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models import ROIMetrics
from app.schemas.roi_metrics import ROIMetricsCreate, ROIMetricsUpdate, ROIMetricsResponse

router = APIRouter(prefix="/api/roi-metrics", tags=["roi-metrics"])


@router.get("/", response_model=List[ROIMetricsResponse])
def get_roi_metrics(
    skip: int = 0,
    limit: int = 100,
    training_program_id: int = None,
    db: Session = Depends(get_db)
):
    """Get ROI metrics records with optional filtering"""
    query = db.query(ROIMetrics)
    
    if training_program_id:
        query = query.filter(ROIMetrics.training_program_id == training_program_id)
    
    records = query.offset(skip).limit(limit).all()
    return records


@router.get("/{record_id}", response_model=ROIMetricsResponse)
def get_roi_metric(record_id: int, db: Session = Depends(get_db)):
    """Get a specific ROI metric record by ID"""
    record = db.query(ROIMetrics).filter(ROIMetrics.id == record_id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ROI metric record not found"
        )
    return record


@router.post("/", response_model=ROIMetricsResponse, status_code=status.HTTP_201_CREATED)
def create_roi_metric(record: ROIMetricsCreate, db: Session = Depends(get_db)):
    """Create a new ROI metric record"""
    db_record = ROIMetrics(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.put("/{record_id}", response_model=ROIMetricsResponse)
def update_roi_metric(
    record_id: int,
    record_update: ROIMetricsUpdate,
    db: Session = Depends(get_db)
):
    """Update an ROI metric record"""
    db_record = db.query(ROIMetrics).filter(ROIMetrics.id == record_id).first()
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ROI metric record not found"
        )
    
    update_data = record_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_record, field, value)
    
    db.commit()
    db.refresh(db_record)
    return db_record


@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_roi_metric(record_id: int, db: Session = Depends(get_db)):
    """Delete an ROI metric record"""
    db_record = db.query(ROIMetrics).filter(ROIMetrics.id == record_id).first()
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ROI metric record not found"
        )
    
    db.delete(db_record)
    db.commit()
    return None


@router.get("/training-program/{program_id}")
def get_program_roi_summary(program_id: int, db: Session = Depends(get_db)):
    """Get ROI summary for a specific training program"""
    records = db.query(ROIMetrics).filter(ROIMetrics.training_program_id == program_id).all()
    
    if not records:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No ROI data found for this training program"
        )
    
    total_investment = sum(r.total_training_cost or 0 for r in records)
    total_return = sum(r.revenue_impact or 0 for r in records)
    roi_percentage = ((total_return - total_investment) / total_investment * 100) if total_investment > 0 else 0
    
    avg_performance_improvement = sum(r.performance_improvement or 0 for r in records) / len(records)
    avg_productivity_gain = sum(r.productivity_gain or 0 for r in records) / len(records)
    avg_time_to_competency = sum(r.time_to_competency or 0 for r in records) / len(records)
    
    return {
        "training_program_id": program_id,
        "total_investment": total_investment,
        "total_return": total_return,
        "roi_percentage": roi_percentage,
        "average_performance_improvement": avg_performance_improvement,
        "average_productivity_gain": avg_productivity_gain,
        "average_time_to_competency": avg_time_to_competency,
        "total_records": len(records)
    }