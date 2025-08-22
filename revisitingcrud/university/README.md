# University Course Management System

A comprehensive RESTful API for managing university students, courses, professors, and enrollments built with FastAPI and Python.

## Features

- **Student Management**: Register, update, and manage student information with automatic GPA calculation
- **Course Management**: Create courses with capacity limits and professor assignments
- **Professor Management**: Manage professor profiles and course assignments
- **Enrollment System**: Handle course enrollments, grades, and withdrawals
- **Automatic GPA Calculation**: Real-time GPA updates based on course grades
- **Capacity Management**: Track course enrollment limits and current capacity
- **Data Validation**: Comprehensive input validation using Pydantic models

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **Pydantic**: Data validation and settings management
- **Python 3.8+**: Core programming language
- **Uvicorn**: ASGI server for running the application

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd university
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the server**
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Access the API**
   - API Base URL: `http://localhost:8000`
   - Interactive API Documentation: `http://localhost:8000/docs`
   - Alternative API Documentation: `http://localhost:8000/redoc`

## API Endpoints

### Students

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/students` | Get all students |
| `POST` | `/students` | Create new student |
| `GET` | `/students/{id}` | Get specific student |
| `PUT` | `/students/{id}` | Update student |
| `DELETE` | `/students/{id}` | Delete student |
| `GET` | `/students/{id}/courses` | Get student's enrolled courses |

### Courses

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/courses` | Get all courses |
| `POST` | `/courses` | Create new course |
| `GET` | `/courses/{id}` | Get specific course |
| `PUT` | `/courses/{id}` | Update course |
| `DELETE` | `/courses/{id}` | Delete course |
| `GET` | `/courses/{id}/students` | Get course roster |

### Professors

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/professors` | Get all professors |
| `POST` | `/professors` | Create new professor |
| `GET` | `/professors/{id}` | Get specific professor |
| `PUT` | `/professors/{id}` | Update professor |
| `DELETE` | `/professors/{id}` | Delete professor |
| `GET` | `/professors/{id}/courses` | Get professor's teaching schedule |

### Enrollments

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/enrollments` | Enroll student in course |
| `GET` | `/enrollments` | Get all enrollments |
| `PUT` | `/enrollments/{student_id}/{course_id}` | Update grade |
| `DELETE` | `/enrollments/{student_id}/{course_id}` | Drop course (withdraw) |

### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check endpoint |

## Data Models

### Student
```json
{
  "id": "string",
  "name": "string",
  "email": "string",
  "major": "string",
  "year": "integer (1-6)",
  "gpa": "float (0.0-4.0)"
}
```

### Course
```json
{
  "id": "string",
  "name": "string",
  "code": "string",
  "credits": "integer (1-6)",
  "professor_id": "string",
  "max_capacity": "integer (1-200)",
  "current_enrollment": "integer"
}
```

### Professor
```json
{
  "id": "string",
  "name": "string",
  "email": "string",
  "department": "string",
  "hire_date": "date"
}
```

### Enrollment
```json
{
  "student_id": "string",
  "course_id": "string",
  "enrollment_date": "datetime",
  "grade": "string (A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F, W, I)"
}
```

## Usage Examples

### 1. Create a Professor
```bash
curl -X POST "http://localhost:8000/professors" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Dr. John Smith",
    "email": "john.smith@university.edu",
    "department": "Computer Science",
    "hire_date": "2020-01-15"
  }'
```

### 2. Create a Course
```bash
curl -X POST "http://localhost:8000/courses" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Introduction to Programming",
    "code": "CS101",
    "credits": 3,
    "professor_id": "professor_id_from_step_1",
    "max_capacity": 30
  }'
```

### 3. Create a Student
```bash
curl -X POST "http://localhost:8000/students" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Doe",
    "email": "jane.doe@student.university.edu",
    "major": "Computer Science",
    "year": 2,
    "gpa": 3.5
  }'
```

### 4. Enroll Student in Course
```bash
curl -X POST "http://localhost:8000/enrollments" \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": "student_id_from_step_3",
    "course_id": "course_id_from_step_2"
  }'
```

### 5. Update Grade
```bash
curl -X PUT "http://localhost:8000/enrollments/student_id_from_step_3/course_id_from_step_2" \
  -H "Content-Type: application/json" \
  -d '{
    "grade": "A"
  }'
```

## Business Logic Features

### Automatic GPA Calculation
- GPA is automatically calculated based on course grades and credits
- Supports standard letter grades (A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F)
- Handles withdrawals (W) and incompletes (I)

### Course Capacity Management
- Tracks current enrollment vs. maximum capacity
- Prevents over-enrollment
- Automatically updates enrollment counts when students withdraw

### Data Integrity
- Email uniqueness validation for students and professors
- Course code uniqueness validation
- Referential integrity (professors must exist before course creation)
- Prevents deletion of professors assigned to courses

### Enrollment Management
- Prevents duplicate enrollments
- Handles course withdrawals gracefully
- Maintains enrollment history

## Error Handling

The API provides comprehensive error handling with appropriate HTTP status codes:

- `400 Bad Request`: Invalid input data or business rule violations
- `404 Not Found`: Requested resource doesn't exist
- `422 Unprocessable Entity`: Validation errors
- `500 Internal Server Error`: Server-side errors

## Development

### Project Structure
```
university/
├── main.py              # Main FastAPI application
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

### Adding New Features
1. Define new Pydantic models in `main.py`
2. Add new endpoints following the existing pattern
3. Update the in-memory database structure if needed
4. Add appropriate validation and error handling

### Testing
The API can be tested using:
- Interactive API documentation at `/docs`
- cURL commands
- Postman or similar API testing tools
- Automated testing frameworks

## Future Enhancements

- Database persistence (PostgreSQL, SQLite)
- Authentication and authorization
- Rate limiting
- Logging and monitoring
- Unit and integration tests
- Docker containerization
- CI/CD pipeline

## License

This project is open source and available under the MIT License.
