from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models import Performance
from app.schemas.performance import PerformanceCreate, PerformanceUpdate, PerformanceResponse

router = APIRouter(prefix="/api/performance", tags=["performance"])


@router.get("/", response_model=List[PerformanceResponse])
def get_performance_records(
    skip: int = 0,
    limit: int = 100,
    employee_id: int = None,
    training_program_id: int = None,
    db: Session = Depends(get_db)
):
    """Get performance records with optional filtering"""
    query = db.query(Performance)
    
    if employee_id:
        query = query.filter(Performance.employee_id == employee_id)
    if training_program_id:
        query = query.filter(Performance.training_program_id == training_program_id)
    
    records = query.offset(skip).limit(limit).all()
    return records


@router.get("/{record_id}", response_model=PerformanceResponse)
def get_performance_record(record_id: int, db: Session = Depends(get_db)):
    """Get a specific performance record by ID"""
    record = db.query(Performance).filter(Performance.id == record_id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Performance record not found"
        )
    return record


@router.post("/", response_model=PerformanceResponse, status_code=status.HTTP_201_CREATED)
def create_performance_record(record: PerformanceCreate, db: Session = Depends(get_db)):
    """Create a new performance record"""
    db_record = Performance(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.put("/{record_id}", response_model=PerformanceResponse)
def update_performance_record(
    record_id: int,
    record_update: PerformanceUpdate,
    db: Session = Depends(get_db)
):
    """Update a performance record"""
    db_record = db.query(Performance).filter(Performance.id == record_id).first()
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Performance record not found"
        )
    
    update_data = record_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_record, field, value)
    
    db.commit()
    db.refresh(db_record)
    return db_record


@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_performance_record(record_id: int, db: Session = Depends(get_db)):
    """Delete a performance record"""
    db_record = db.query(Performance).filter(Performance.id == record_id).first()
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Performance record not found"
        )
    
    db.delete(db_record)
    db.commit()
    return None


@router.get("/employee/{employee_id}")
def get_employee_performance_history(employee_id: int, db: Session = Depends(get_db)):
    """Get performance history for a specific employee"""
    records = db.query(Performance).filter(Performance.employee_id == employee_id).all()
    
    if not records:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No performance records found for this employee"
        )
    
    return {
        "employee_id": employee_id,
        "total_records": len(records),
        "records": [
            {
                "id": record.id,
                "assessment_date": record.assessment_date,
                "performance_type": record.performance_type.value,
                "overall_score": record.overall_score,
                "skill_score": record.skill_score,
                "productivity_score": record.productivity_score,
                "quality_score": record.quality_score,
                "efficiency_score": record.efficiency_score
            }
            for record in records
        ]
    }


@router.get("/training-program/{program_id}")
def get_program_performance_summary(program_id: int, db: Session = Depends(get_db)):
    """Get performance summary for a specific training program"""
    from app.models.performance import PerformanceType
    
    pre_training = db.query(Performance).filter(
        Performance.training_program_id == program_id,
        Performance.performance_type == PerformanceType.PRE_TRAINING
    ).all()
    
    post_training = db.query(Performance).filter(
        Performance.training_program_id == program_id,
        Performance.performance_type == PerformanceType.POST_TRAINING
    ).all()
    
    if not pre_training and not post_training:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No performance data found for this training program"
        )
    
    avg_pre_score = sum(r.overall_score or 0 for r in pre_training) / len(pre_training) if pre_training else 0
    avg_post_score = sum(r.overall_score or 0 for r in post_training) / len(post_training) if post_training else 0
    
    return {
        "training_program_id": program_id,
        "pre_training_participants": len(pre_training),
        "post_training_participants": len(post_training),
        "average_pre_training_score": avg_pre_score,
        "average_post_training_score": avg_post_score,
        "average_improvement": avg_post_score - avg_pre_score,
        "improvement_percentage": ((avg_post_score - avg_pre_score) / avg_pre_score * 100) if avg_pre_score > 0 else 0
    }