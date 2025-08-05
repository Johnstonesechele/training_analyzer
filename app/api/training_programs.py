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