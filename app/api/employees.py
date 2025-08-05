from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.database import get_db
from app.models import schemas
from app.models.database_models import Employee
from app.models.schemas import EmployeeStatus

router = APIRouter(prefix="/employees", tags=["employees"])

@router.post("/", response_model=schemas.Employee)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    """Create a new employee"""
    # Check if employee_id already exists
    existing_employee = db.query(Employee).filter(Employee.employee_id == employee.employee_id).first()
    if existing_employee:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    
    # Check if email already exists
    existing_email = db.query(Employee).filter(Employee.email == employee.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    db_employee = Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

@router.get("/", response_model=List[schemas.Employee])
def get_employees(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    department: Optional[str] = None,
    status: Optional[EmployeeStatus] = None,
    db: Session = Depends(get_db)
):
    """Get list of employees with optional filtering"""
    query = db.query(Employee)
    
    if department:
        query = query.filter(Employee.department == department)
    
    if status:
        query = query.filter(Employee.status == status)
    
    employees = query.offset(skip).limit(limit).all()
    return employees

@router.get("/{employee_id}", response_model=schemas.Employee)
=======
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse

router = APIRouter(prefix="/api/employees", tags=["employees"])


@router.get("/", response_model=List[EmployeeResponse])
def get_employees(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all employees"""
    employees = db.query(Employee).offset(skip).limit(limit).all()
    return employees


@router.get("/{employee_id}", response_model=EmployeeResponse)
           
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    """Get a specific employee by ID"""
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@router.put("/{employee_id}", response_model=schemas.Employee)
def update_employee(
    employee_id: int, 
    employee_update: schemas.EmployeeUpdate, 
    db: Session = Depends(get_db)
):
    """Update an employee"""
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    update_data = employee_update.dict(exclude_unset=True)
    
    # Check email uniqueness if email is being updated
    if "email" in update_data and update_data["email"] != employee.email:
        existing_email = db.query(Employee).filter(Employee.email == update_data["email"]).first()
        if existing_email:
            raise HTTPException(status_code=400, detail="Email already exists")
    
    for field, value in update_data.items():
        setattr(employee, field, value)
    
    employee.updated_at = datetime.now()
    db.commit()
    db.refresh(employee)
    return employee

@router.delete("/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    """Delete an employee (soft delete by setting status to terminated)"""
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    employee.status = EmployeeStatus.TERMINATED
    employee.updated_at = datetime.now()
    db.commit()
    return {"message": "Employee terminated successfully"}

@router.get("/{employee_id}/training-history")
def get_employee_training_history(employee_id: int, db: Session = Depends(get_db)):
    """Get training history for a specific employee"""
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    training_history = []
    for enrollment in employee.training_enrollments:
        training_history.append({
            "enrollment_id": enrollment.id,
            "training_program_name": enrollment.training_program.name,
            "training_program_category": enrollment.training_program.category,
            "enrollment_date": enrollment.enrollment_date,
            "start_date": enrollment.start_date,
            "completion_date": enrollment.completion_date,
            "completion_status": enrollment.completion_status,
            "satisfaction_score": enrollment.satisfaction_score,
            "engagement_score": enrollment.engagement_score
        })
    
    return {
        "employee_id": employee_id,
        "employee_name": f"{employee.first_name} {employee.last_name}",
        "training_history": training_history
    }

@router.get("/{employee_id}/performance-metrics")
def get_employee_performance_metrics(
    employee_id: int, 
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get performance metrics for a specific employee"""
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    metrics = []
    for metric in employee.performance_metrics[:limit]:
        metrics.append({
            "id": metric.id,
            "metric_name": metric.metric_name,
            "metric_value": metric.metric_value,
            "metric_unit": metric.metric_unit,
            "measurement_date": metric.measurement_date,
            "target_value": metric.target_value,
            "notes": metric.notes
        })
    
    return {
        "employee_id": employee_id,
        "employee_name": f"{employee.first_name} {employee.last_name}",
        "performance_metrics": metrics
    }

@router.get("/departments/list")
def get_departments(db: Session = Depends(get_db)):
    """Get list of all departments"""
    departments = db.query(Employee.department).distinct().all()
    return [dept[0] for dept in departments if dept[0]]

@router.get("/positions/list")
def get_positions(db: Session = Depends(get_db)):
    """Get list of all positions"""
    positions = db.query(Employee.position).distinct().all()
    return [pos[0] for pos in positions if pos[0]]
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    return employee


@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    """Create a new employee"""
    # Check if employee with same email already exists
    existing_employee = db.query(Employee).filter(Employee.email == employee.email).first()
    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Employee with this email already exists"
        )
    
    db_employee = Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee_update: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    """Update an employee"""
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not db_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    update_data = employee_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_employee, field, value)
    
    db.commit()
    db.refresh(db_employee)
    return db_employee


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    """Delete an employee"""
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not db_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    db.delete(db_employee)
    db.commit()
    return None


@router.get("/{employee_id}/performance")
def get_employee_performance(employee_id: int, db: Session = Depends(get_db)):
    """Get performance data for a specific employee"""
    from app.analytics.performance_analyzer import PerformanceAnalyzer
    
    analyzer = PerformanceAnalyzer(db)
    performance_data = analyzer.get_performance_by_employee(employee_id)
    
    if not performance_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No performance data found for this employee"
        )
    
    return performance_data
