from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.database import get_db
from app.models import schemas
from app.models.database_models import TrainingProgram, TrainingEnrollment
from app.models.schemas import TrainingStatus

router = APIRouter(prefix="/training-programs", tags=["training-programs"])

@router.post("/", response_model=schemas.TrainingProgram)
def create_training_program(program: schemas.TrainingProgramCreate, db: Session = Depends(get_db)):
    """Create a new training program"""
    db_program = TrainingProgram(**program.dict())
    db.add(db_program)
    db.commit()
    db.refresh(db_program)
    return db_program

@router.get("/", response_model=List[schemas.TrainingProgram])
def get_training_programs(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    category: Optional[str] = None,
    status: Optional[TrainingStatus] = None,
    db: Session = Depends(get_db)
):
    """Get list of training programs with optional filtering"""
    query = db.query(TrainingProgram)
    
    if category:
        query = query.filter(TrainingProgram.category == category)
    
    if status:
        query = query.filter(TrainingProgram.status == status)
    
    programs = query.offset(skip).limit(limit).all()
    return programs

@router.get("/{program_id}", response_model=schemas.TrainingProgram)
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models import TrainingProgram
from app.schemas.training_program import TrainingProgramCreate, TrainingProgramUpdate, TrainingProgramResponse

router = APIRouter(prefix="/api/training-programs", tags=["training-programs"])


@router.get("/", response_model=List[TrainingProgramResponse])
def get_training_programs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all training programs"""
    programs = db.query(TrainingProgram).offset(skip).limit(limit).all()
    return programs


@router.get("/{program_id}", response_model=TrainingProgramResponse)
def get_training_program(program_id: int, db: Session = Depends(get_db)):
    """Get a specific training program by ID"""
    program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Training program not found")
    return program

@router.put("/{program_id}", response_model=schemas.TrainingProgram)
def update_training_program(
    program_id: int, 
    program_update: schemas.TrainingProgramUpdate, 
    db: Session = Depends(get_db)
):
    """Update a training program"""
    program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Training program not found")
    
    update_data = program_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(program, field, value)
    
    program.updated_at = datetime.now()
    db.commit()
    db.refresh(program)
    return program

@router.delete("/{program_id}")
def delete_training_program(program_id: int, db: Session = Depends(get_db)):
    """Delete a training program (soft delete by setting status to cancelled)"""
    program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Training program not found")
    
    program.status = TrainingStatus.CANCELLED
    program.updated_at = datetime.now()
    db.commit()
    return {"message": "Training program cancelled successfully"}

@router.get("/{program_id}/enrollments")
def get_program_enrollments(
    program_id: int, 
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Get enrollments for a specific training program"""
    program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Training program not found")
    
    enrollments = db.query(TrainingEnrollment).filter(
        TrainingEnrollment.training_program_id == program_id
    ).offset(skip).limit(limit).all()
    
    enrollment_data = []
    for enrollment in enrollments:
        employee = enrollment.employee
        enrollment_data.append({
            "enrollment_id": enrollment.id,
            "employee_id": employee.id,
            "employee_name": f"{employee.first_name} {employee.last_name}",
            "employee_department": employee.department,
            "enrollment_date": enrollment.enrollment_date,
            "start_date": enrollment.start_date,
            "completion_date": enrollment.completion_date,
            "completion_status": enrollment.completion_status,
            "attendance_percentage": enrollment.attendance_percentage,
            "satisfaction_score": enrollment.satisfaction_score,
            "engagement_score": enrollment.engagement_score,
            "time_spent_hours": enrollment.time_spent_hours
        })
    
    return {
        "program_id": program_id,
        "program_name": program.name,
        "total_enrollments": len(program.enrollments),
        "enrollments": enrollment_data
    }

@router.post("/{program_id}/enroll")
def enroll_employee(
    program_id: int,
    enrollment: schemas.TrainingEnrollmentCreate,
    db: Session = Depends(get_db)
):
    """Enroll an employee in a training program"""
    # Verify program exists
    program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Training program not found")
    
    # Check if employee is already enrolled
    existing_enrollment = db.query(TrainingEnrollment).filter(
        TrainingEnrollment.employee_id == enrollment.employee_id,
        TrainingEnrollment.training_program_id == program_id
    ).first()
    
    if existing_enrollment:
        raise HTTPException(status_code=400, detail="Employee already enrolled in this program")
    
    # Check program capacity
    if program.max_participants:
        current_enrollments = db.query(TrainingEnrollment).filter(
            TrainingEnrollment.training_program_id == program_id
        ).count()
        
        if current_enrollments >= program.max_participants:
            raise HTTPException(status_code=400, detail="Training program is at capacity")
    
    # Create enrollment
    enrollment_data = enrollment.dict()
    enrollment_data["training_program_id"] = program_id
    
    db_enrollment = TrainingEnrollment(**enrollment_data)
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    
    return {
        "message": "Employee enrolled successfully",
        "enrollment_id": db_enrollment.id,
        "program_name": program.name,
        "employee_id": enrollment.employee_id
    }

@router.get("/{program_id}/statistics")
def get_program_statistics(program_id: int, db: Session = Depends(get_db)):
    """Get statistics for a specific training program"""
    program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Training program not found")
    
    enrollments = db.query(TrainingEnrollment).filter(
        TrainingEnrollment.training_program_id == program_id
    ).all()
    
    if not enrollments:
        return {
            "program_id": program_id,
            "program_name": program.name,
            "total_enrollments": 0,
            "completion_rate": 0,
            "average_satisfaction": None,
            "average_engagement": None,
            "average_time_spent": 0
        }
    
    total_enrollments = len(enrollments)
    completed = len([e for e in enrollments if e.completion_status == "completed"])
    completion_rate = (completed / total_enrollments) * 100 if total_enrollments > 0 else 0
    
    satisfaction_scores = [e.satisfaction_score for e in enrollments if e.satisfaction_score is not None]
    engagement_scores = [e.engagement_score for e in enrollments if e.engagement_score is not None]
    time_spent = [e.time_spent_hours for e in enrollments if e.time_spent_hours is not None]
    
    avg_satisfaction = sum(satisfaction_scores) / len(satisfaction_scores) if satisfaction_scores else None
    avg_engagement = sum(engagement_scores) / len(engagement_scores) if engagement_scores else None
    avg_time_spent = sum(time_spent) / len(time_spent) if time_spent else 0
    
    return {
        "program_id": program_id,
        "program_name": program.name,
        "total_enrollments": total_enrollments,
        "completion_rate": round(completion_rate, 2),
        "average_satisfaction": round(avg_satisfaction, 2) if avg_satisfaction else None,
        "average_engagement": round(avg_engagement, 2) if avg_engagement else None,
        "average_time_spent": round(avg_time_spent, 2)
    }

@router.get("/categories/list")
def get_categories(db: Session = Depends(get_db)):
    """Get list of all training categories"""
    categories = db.query(TrainingProgram.category).distinct().all()
    return [cat[0] for cat in categories if cat[0]]
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training program not found"
        )
    return program


@router.post("/", response_model=TrainingProgramResponse, status_code=status.HTTP_201_CREATED)
def create_training_program(program: TrainingProgramCreate, db: Session = Depends(get_db)):
    """Create a new training program"""
    db_program = TrainingProgram(**program.dict())
    db.add(db_program)
    db.commit()
    db.refresh(db_program)
    return db_program


@router.put("/{program_id}", response_model=TrainingProgramResponse)
def update_training_program(
    program_id: int,
    program_update: TrainingProgramUpdate,
    db: Session = Depends(get_db)
):
    """Update a training program"""
    db_program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not db_program:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training program not found"
        )
    
    update_data = program_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_program, field, value)
    
    db.commit()
    db.refresh(db_program)
    return db_program


@router.delete("/{program_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_training_program(program_id: int, db: Session = Depends(get_db)):
    """Delete a training program"""
    db_program = db.query(TrainingProgram).filter(TrainingProgram.id == program_id).first()
    if not db_program:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training program not found"
        )
    
    db.delete(db_program)
    db.commit()
    return None


@router.get("/{program_id}/participants")
def get_program_participants(program_id: int, db: Session = Depends(get_db)):
    """Get participants for a specific training program"""
    from app.models import Performance, Employee
    
    # Get employees who have performance records for this program
    participants = db.query(Employee).join(Performance).filter(
        Performance.training_program_id == program_id
    ).distinct().all()
    
    return [{"id": p.id, "name": f"{p.first_name} {p.last_name}", "email": p.email} for p in participants]


@router.get("/{program_id}/effectiveness")
def get_program_effectiveness(program_id: int, db: Session = Depends(get_db)):
    """Get effectiveness metrics for a specific training program"""
    from app.analytics.report_generator import ReportGenerator
    
    generator = ReportGenerator(db)
    effectiveness_data = generator.generate_training_program_report(program_id)
    
    return effectiveness_data
