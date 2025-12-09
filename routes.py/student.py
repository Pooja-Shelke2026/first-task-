from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Student
from schemas import StudentCreate, StudentOut, StudentUpdate
from database import get_db

router = APIRouter(prefix="/students", tags=["Students"])

# CREATE
@router.post("/", response_model=StudentOut)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(name=student.name, year=student.year)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

# GET BY ID
@router.get("/{id}", response_model=StudentOut)
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# UPDATE BY ID
@router.put("/{id}", response_model=StudentOut)
def update_student(id: int, new_data: StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = new_data.name
    student.year = new_data.year
    db.commit()
    db.refresh(student)
    return student

# DELETE BY ID
@router.delete("/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
    return {"message": "Student deleted"}

# FILTER BY YEAR
@router.get("/filter/{year}", response_model=list[StudentOut])
def filter_students_by_year(year: int, db: Session = Depends(get_db)):
    return db.query(Student).filter(Student.year == year).all()
