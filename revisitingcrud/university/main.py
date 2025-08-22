from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Dict, Any
from datetime import datetime, date
import uuid

app = FastAPI(
    title="University Course Management System",
    description="A comprehensive RESTful API for managing university students, courses, professors, and enrollments",
    version="1.0.0"
)

# Data Models
class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    major: str = Field(..., min_length=1, max_length=100)
    year: int = Field(..., ge=1, le=6)
    gpa: float = Field(..., ge=0.0, le=4.0)

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[str] = Field(None, regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    major: Optional[str] = Field(None, min_length=1, max_length=100)
    year: Optional[int] = Field(None, ge=1, le=6)
    gpa: Optional[float] = Field(None, ge=0.0, le=4.0)

class Student(StudentBase):
    id: str
    gpa: float

class ProfessorBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    department: str = Field(..., min_length=1, max_length=100)
    hire_date: date

class ProfessorCreate(ProfessorBase):
    pass

class ProfessorUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[str] = Field(None, regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    department: Optional[str] = Field(None, min_length=1, max_length=100)
    hire_date: Optional[date] = None

class Professor(ProfessorBase):
    id: str

class CourseBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=3, max_length=10)
    credits: int = Field(..., ge=1, le=6)
    professor_id: str
    max_capacity: int = Field(..., ge=1, le=200)

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    code: Optional[str] = Field(None, min_length=3, max_length=10)
    credits: Optional[int] = Field(None, ge=1, le=6)
    professor_id: Optional[str] = None
    max_capacity: Optional[int] = Field(None, ge=1, le=200)

class Course(CourseBase):
    id: str
    current_enrollment: int = 0

class EnrollmentBase(BaseModel):
    student_id: str
    course_id: str
    grade: Optional[str] = Field(None, regex=r"^[A-F][+-]?$|^W$|^I$")

class EnrollmentCreate(EnrollmentBase):
    pass

class EnrollmentUpdate(BaseModel):
    grade: Optional[str] = Field(None, regex=r"^[A-F][+-]?$|^W$|^I$")

class Enrollment(EnrollmentBase):
    enrollment_date: datetime
    grade: Optional[str] = None

# In-memory database
db = {
    "students": {},
    "courses": {},
    "professors": {},
    "enrollments": {}
}

# Helper functions
def calculate_gpa(student_id: str) -> float:
    """Calculate GPA based on enrolled courses with grades"""
    total_points = 0
    total_credits = 0
    
    for enrollment in db["enrollments"].values():
        if enrollment["student_id"] == student_id and enrollment["grade"]:
            course_id = enrollment["course_id"]
            if course_id in db["courses"]:
                credits = db["courses"][course_id]["credits"]
                grade = enrollment["grade"]
                
                # Grade point mapping
                grade_points = {
                    "A+": 4.0, "A": 4.0, "A-": 3.7,
                    "B+": 3.3, "B": 3.0, "B-": 2.7,
                    "C+": 2.3, "C": 2.0, "C-": 1.7,
                    "D+": 1.3, "D": 1.0, "D-": 0.7,
                    "F": 0.0
                }
                
                if grade in grade_points:
                    total_points += grade_points[grade] * credits
                    total_credits += credits
    
    return round(total_points / total_credits, 2) if total_credits > 0 else 0.0

def update_course_enrollment(course_id: str):
    """Update current enrollment count for a course"""
    count = sum(1 for enrollment in db["enrollments"].values() 
                if enrollment["course_id"] == course_id and enrollment["grade"] != "W")
    db["courses"][course_id]["current_enrollment"] = count

# Student endpoints
@app.get("/students", response_model=List[Student], tags=["Students"])
async def get_students():
    """Get all students"""
    return list(db["students"].values())

@app.post("/students", response_model=Student, status_code=status.HTTP_201_CREATED, tags=["Students"])
async def create_student(student: StudentCreate):
    """Create a new student"""
    student_id = str(uuid.uuid4())
    
    # Check if email already exists
    for existing_student in db["students"].values():
        if existing_student["email"] == student.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    student_data = student.dict()
    student_data["id"] = student_id
    
    db["students"][student_id] = student_data
    return student_data

@app.get("/students/{student_id}", response_model=Student, tags=["Students"])
async def get_student(student_id: str):
    """Get a specific student by ID"""
    if student_id not in db["students"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return db["students"][student_id]

@app.put("/students/{student_id}", response_model=Student, tags=["Students"])
async def update_student(student_id: str, student_update: StudentUpdate):
    """Update student information"""
    if student_id not in db["students"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    # Check if email already exists for another student
    if student_update.email:
        for sid, existing_student in db["students"].items():
            if sid != student_id and existing_student["email"] == student_update.email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered by another student"
                )
    
    update_data = student_update.dict(exclude_unset=True)
    db["students"][student_id].update(update_data)
    
    # Recalculate GPA if grades exist
    if any(e["student_id"] == student_id and e["grade"] for e in db["enrollments"].values()):
        db["students"][student_id]["gpa"] = calculate_gpa(student_id)
    
    return db["students"][student_id]

@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Students"])
async def delete_student(student_id: str):
    """Delete a student"""
    if student_id not in db["students"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    # Remove all enrollments for this student
    enrollments_to_remove = [
        enrollment_id for enrollment_id, enrollment in db["enrollments"].items()
        if enrollment["student_id"] == student_id
    ]
    
    for enrollment_id in enrollments_to_remove:
        course_id = db["enrollments"][enrollment_id]["course_id"]
        del db["enrollments"][enrollment_id]
        update_course_enrollment(course_id)
    
    del db["students"][student_id]
    return None

@app.get("/students/{student_id}/courses", tags=["Students"])
async def get_student_courses(student_id: str):
    """Get all courses a student is enrolled in"""
    if student_id not in db["students"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    student_courses = []
    for enrollment in db["enrollments"].values():
        if enrollment["student_id"] == student_id and enrollment["grade"] != "W":
            course_id = enrollment["course_id"]
            if course_id in db["courses"]:
                course_info = db["courses"][course_id].copy()
                course_info["enrollment_date"] = enrollment["enrollment_date"]
                course_info["grade"] = enrollment["grade"]
                student_courses.append(course_info)
    
    return student_courses

# Course endpoints
@app.get("/courses", response_model=List[Course], tags=["Courses"])
async def get_courses():
    """Get all courses"""
    return list(db["courses"].values())

@app.post("/courses", response_model=Course, status_code=status.HTTP_201_CREATED, tags=["Courses"])
async def create_course(course: CourseCreate):
    """Create a new course"""
    course_id = str(uuid.uuid4())
    
    # Check if professor exists
    if course.professor_id not in db["professors"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Professor not found"
        )
    
    # Check if course code already exists
    for existing_course in db["courses"].values():
        if existing_course["code"] == course.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Course code already exists"
            )
    
    course_data = course.dict()
    course_data["id"] = course_id
    course_data["current_enrollment"] = 0
    
    db["courses"][course_id] = course_data
    return course_data

@app.get("/courses/{course_id}", response_model=Course, tags=["Courses"])
async def get_course(course_id: str):
    """Get a specific course by ID"""
    if course_id not in db["courses"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return db["courses"][course_id]

@app.put("/courses/{course_id}", response_model=Course, tags=["Courses"])
async def update_course(course_id: str, course_update: CourseUpdate):
    """Update course information"""
    if course_id not in db["courses"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Check if professor exists if updating professor_id
    if course_update.professor_id and course_update.professor_id not in db["professors"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Professor not found"
        )
    
    # Check if course code already exists for another course
    if course_update.code:
        for cid, existing_course in db["courses"].items():
            if cid != course_id and existing_course["code"] == course_update.code:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Course code already exists"
                )
    
    update_data = course_update.dict(exclude_unset=True)
    db["courses"][course_id].update(update_data)
    
    return db["courses"][course_id]

@app.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Courses"])
async def delete_course(course_id: str):
    """Delete a course"""
    if course_id not in db["courses"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Remove all enrollments for this course
    enrollments_to_remove = [
        enrollment_id for enrollment_id, enrollment in db["enrollments"].items()
        if enrollment["course_id"] == course_id
    ]
    
    for enrollment_id in enrollments_to_remove:
        del db["enrollments"][enrollment_id]
    
    del db["courses"][course_id]
    return None

@app.get("/courses/{course_id}/students", tags=["Courses"])
async def get_course_roster(course_id: str):
    """Get all students enrolled in a specific course"""
    if course_id not in db["courses"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    course_students = []
    for enrollment in db["enrollments"].values():
        if enrollment["course_id"] == course_id and enrollment["grade"] != "W":
            student_id = enrollment["student_id"]
            if student_id in db["students"]:
                student_info = db["students"][student_id].copy()
                student_info["enrollment_date"] = enrollment["enrollment_date"]
                student_info["grade"] = enrollment["grade"]
                course_students.append(student_info)
    
    return course_students

# Professor endpoints
@app.get("/professors", response_model=List[Professor], tags=["Professors"])
async def get_professors():
    """Get all professors"""
    return list(db["professors"].values())

@app.post("/professors", response_model=Professor, status_code=status.HTTP_201_CREATED, tags=["Professors"])
async def create_professor(professor: ProfessorCreate):
    """Create a new professor"""
    professor_id = str(uuid.uuid4())
    
    # Check if email already exists
    for existing_professor in db["professors"].values():
        if existing_professor["email"] == professor.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    professor_data = professor.dict()
    professor_data["id"] = professor_id
    
    db["professors"][professor_id] = professor_data
    return professor_data

@app.get("/professors/{professor_id}", response_model=Professor, tags=["Professors"])
async def get_professor(professor_id: str):
    """Get a specific professor by ID"""
    if professor_id not in db["professors"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Professor not found"
        )
    return db["professors"][professor_id]

@app.put("/professors/{professor_id}", response_model=Professor, tags=["Professors"])
async def update_professor(professor_id: str, professor_update: ProfessorUpdate):
    """Update professor information"""
    if professor_id not in db["professors"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Professor not found"
        )
    
    # Check if email already exists for another professor
    if professor_update.email:
        for pid, existing_professor in db["professors"].items():
            if pid != professor_id and existing_professor["email"] == professor_update.email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered by another professor"
                )
    
    update_data = professor_update.dict(exclude_unset=True)
    db["professors"][professor_id].update(update_data)
    
    return db["professors"][professor_id]

@app.delete("/professors/{professor_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Professors"])
async def delete_professor(professor_id: str):
    """Delete a professor"""
    if professor_id not in db["professors"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Professor not found"
        )
    
    # Check if professor is assigned to any courses
    for course in db["courses"].values():
        if course["professor_id"] == professor_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot delete professor assigned to courses"
            )
    
    del db["professors"][professor_id]
    return None

@app.get("/professors/{professor_id}/courses", tags=["Professors"])
async def get_professor_courses(professor_id: str):
    """Get all courses taught by a specific professor"""
    if professor_id not in db["professors"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Professor not found"
        )
    
    professor_courses = []
    for course in db["courses"].values():
        if course["professor_id"] == professor_id:
            professor_courses.append(course)
    
    return professor_courses

# Enrollment endpoints
@app.post("/enrollments", response_model=Enrollment, status_code=status.HTTP_201_CREATED, tags=["Enrollments"])
async def create_enrollment(enrollment: EnrollmentCreate):
    """Enroll a student in a course"""
    # Check if student exists
    if enrollment.student_id not in db["students"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student not found"
        )
    
    # Check if course exists
    if enrollment.course_id not in db["courses"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course not found"
        )
    
    # Check if already enrolled
    for existing_enrollment in db["enrollments"].values():
        if (existing_enrollment["student_id"] == enrollment.student_id and 
            existing_enrollment["course_id"] == enrollment.course_id and
            existing_enrollment["grade"] != "W"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student already enrolled in this course"
            )
    
    # Check course capacity
    course = db["courses"][enrollment.course_id]
    if course["current_enrollment"] >= course["max_capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is at maximum capacity"
        )
    
    enrollment_id = f"{enrollment.student_id}_{enrollment.course_id}"
    enrollment_data = enrollment.dict()
    enrollment_data["enrollment_date"] = datetime.now()
    
    db["enrollments"][enrollment_id] = enrollment_data
    
    # Update course enrollment count
    update_course_enrollment(enrollment.course_id)
    
    return enrollment_data

@app.get("/enrollments", tags=["Enrollments"])
async def get_enrollments():
    """Get all enrollments"""
    return list(db["enrollments"].values())

@app.put("/enrollments/{student_id}/{course_id}", response_model=Enrollment, tags=["Enrollments"])
async def update_enrollment_grade(student_id: str, course_id: str, grade_update: EnrollmentUpdate):
    """Update grade for a student in a course"""
    enrollment_id = f"{student_id}_{course_id}"
    
    if enrollment_id not in db["enrollments"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found"
        )
    
    # Update grade
    db["enrollments"][enrollment_id]["grade"] = grade_update.grade
    
    # Recalculate student GPA if grade is provided
    if grade_update.grade and grade_update.grade != "W":
        db["students"][student_id]["gpa"] = calculate_gpa(student_id)
    
    # Update course enrollment count if withdrawing
    if grade_update.grade == "W":
        update_course_enrollment(course_id)
    
    return db["enrollments"][enrollment_id]

@app.delete("/enrollments/{student_id}/{course_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Enrollments"])
async def drop_course(student_id: str, course_id: str):
    """Drop a course (withdraw enrollment)"""
    enrollment_id = f"{student_id}_{course_id}"
    
    if enrollment_id not in db["enrollments"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found"
        )
    
    # Mark as withdrawn instead of deleting
    db["enrollments"][enrollment_id]["grade"] = "W"
    
    # Update course enrollment count
    update_course_enrollment(course_id)
    
    return None

# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
