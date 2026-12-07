'''Take class Student (roll_no, name, std, marks) implement CRUD operations using FastAPI. NOTE: instead of dictionary , use list.'''

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    roll_no: int
    name: str
    std: str
    marks: float

# Initialized with matching fields (std and marks)
students = [
    Student(roll_no=1, name="Aarav", std="10th", marks=88.5),
    Student(roll_no=2, name="Diya", std="10th", marks=92.0)
]

# READ ALL: Get all students
@app.get("/students/")
async def get_all_students():
    return students

# READ ONE: Get a single student by roll_no
@app.get("/students/{roll_no}")
async def get_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s
    return {"error": "Student not found"}  # Outside the loop!

# CREATE: Add a new student
@app.post("/students/")
async def add_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            return {"error": "Roll number already exists"}
    
    students.append(student)
    return {"message": "Student added successfully", "student": student}

# UPDATE: Update an existing student's details
@app.put("/students/{roll_no}")
async def update_student(roll_no: int, updated_student: Student):
    for index, s in enumerate(students):
        if s.roll_no == roll_no:
            students[index] = updated_student
            return {"message": "Student updated successfully", "student": updated_student}
            
    return {"error": "Student not found"}

# DELETE: Remove a student by roll_no
@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for index, s in enumerate(students):
        if s.roll_no == roll_no:
            deleted_student = students.pop(index)
            return {"message": "Student deleted successfully", "student": deleted_student}
            
    return {"error": "Student not found"}
