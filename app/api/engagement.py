from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models import Engagement
from app.schemas.engagement import EngagementCreate, EngagementUpdate, EngagementResponse

router = APIRouter(prefix="/api/engagement", tags=["engagement"])


@router.get("/", response_model=List[EngagementResponse])
def get_engagement_records(
    skip: int = 0,
    limit: int = 100,
    employee_id: int = None,
    training_program_id: int = None,
    db: Session = Depends(get_db)
):
    """Get engagement records with optional filtering"""
    query = db.query(Engagement)
    
    if employee_id:
        query = query.filter(Engagement.employee_id == employee_id)
    if training_program_id:
        query = query.filter(Engagement.training_program_id == training_program_id)
    
    records = query.offset(skip).limit(limit).all()
    return records


@router.get("/{record_id}", response_model=EngagementResponse)
def get_engagement_record(record_id: int, db: Session = Depends(get_db)):
    """Get a specific engagement record by ID"""
    record = db.query(Engagement).filter(Engagement.id == record_id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engagement record not found"
        )
    return record


@router.post("/", response_model=EngagementResponse, status_code=status.HTTP_201_CREATED)
def create_engagement_record(record: EngagementCreate, db: Session = Depends(get_db)):
    """Create a new engagement record"""
    db_record = Engagement(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.put("/{record_id}", response_model=EngagementResponse)
def update_engagement_record(
    record_id: int,
    record_update: EngagementUpdate,
    db: Session = Depends(get_db)
):
    """Update an engagement record"""
    db_record = db.query(Engagement).filter(Engagement.id == record_id).first()
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engagement record not found"
        )
    
    update_data = record_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_record, field, value)
    
    db.commit()
    db.refresh(db_record)
    return db_record


@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_engagement_record(record_id: int, db: Session = Depends(get_db)):
    """Delete an engagement record"""
    db_record = db.query(Engagement).filter(Engagement.id == record_id).first()
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engagement record not found"
        )
    
    db.delete(db_record)
    db.commit()
    return None


@router.get("/employee/{employee_id}")
def get_employee_engagement_history(employee_id: int, db: Session = Depends(get_db)):
    """Get engagement history for a specific employee"""
    records = db.query(Engagement).filter(Engagement.employee_id == employee_id).all()
    
    if not records:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No engagement records found for this employee"
        )
    
    return {
        "employee_id": employee_id,
        "total_records": len(records),
        "records": [
            {
                "id": record.id,
                "assessment_date": record.assessment_date,
                "engagement_type": record.engagement_type.value,
                "participation_rate": record.participation_rate,
                "satisfaction_score": record.satisfaction_score,
                "completion_rate": record.completion_rate,
                "time_spent_training": record.time_spent_training
            }
            for record in records
        ]
    }


@router.get("/training-program/{program_id}")
def get_program_engagement_summary(program_id: int, db: Session = Depends(get_db)):
    """Get engagement summary for a specific training program"""
    records = db.query(Engagement).filter(Engagement.training_program_id == program_id).all()
    
    if not records:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No engagement data found for this training program"
        )
    
    avg_participation = sum(r.participation_rate or 0 for r in records) / len(records)
    avg_satisfaction = sum(r.satisfaction_score or 0 for r in records) / len(records)
    avg_completion = sum(r.completion_rate or 0 for r in records) / len(records)
    total_time_spent = sum(r.time_spent_training or 0 for r in records)
    would_recommend_count = len([r for r in records if r.would_recommend])
    found_valuable_count = len([r for r in records if r.found_valuable])
    
    return {
        "training_program_id": program_id,
        "total_participants": len(records),
        "average_participation_rate": avg_participation,
        "average_satisfaction_score": avg_satisfaction,
        "average_completion_rate": avg_completion,
        "total_time_spent_training": total_time_spent,
        "would_recommend_percentage": (would_recommend_count / len(records)) * 100,
        "found_valuable_percentage": (found_valuable_count / len(records)) * 100
    }