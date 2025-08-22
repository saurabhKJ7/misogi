# University Course Management System - Project Overview

## Project Summary

This is a complete, production-ready RESTful API for a university course management system built with FastAPI and Python. The system provides comprehensive CRUD operations for managing students, courses, professors, and enrollments with advanced business logic features.

## Complete Feature Set

### ✅ Core CRUD Operations
- **Students**: Create, read, update, delete with automatic GPA calculation
- **Courses**: Create, read, update, delete with capacity management
- **Professors**: Create, read, update, delete with course assignment tracking
- **Enrollments**: Create, read, update, delete with grade management

### ✅ Advanced Business Logic
- **Automatic GPA Calculation**: Real-time GPA updates based on course grades and credits
- **Course Capacity Management**: Prevents over-enrollment and tracks current capacity
- **Data Integrity**: Email uniqueness, course code uniqueness, referential integrity
- **Enrollment Management**: Handles withdrawals, prevents duplicates, maintains history

### ✅ API Features
- **RESTful Design**: Follows REST principles with proper HTTP status codes
- **Input Validation**: Comprehensive validation using Pydantic models
- **Error Handling**: Proper error responses with meaningful messages
- **API Documentation**: Auto-generated interactive documentation at `/docs`

## Project Structure

```
university/
├── main.py              # Main FastAPI application with all endpoints
├── requirements.txt     # Python dependencies
├── README.md           # Comprehensive documentation
├── test_api.py         # Test script to demonstrate functionality
├── start.sh            # Unix/Mac startup script
├── start.bat           # Windows startup script
└── PROJECT_OVERVIEW.md # This file
```

## Key Implementation Details

### Data Models
- **Student**: ID, name, email, major, year, GPA
- **Course**: ID, name, code, credits, professor_id, max_capacity, current_enrollment
- **Professor**: ID, name, email, department, hire_date
- **Enrollment**: student_id, course_id, enrollment_date, grade

### Database Design
- **In-memory Dictionary-based**: Fast, simple, suitable for development and testing
- **Relationship Management**: Proper handling of entity relationships
- **Data Consistency**: Automatic updates when related data changes

### API Endpoints Structure
- **Base URL**: `http://localhost:8000`
- **Students**: `/students` (CRUD + courses)
- **Courses**: `/courses` (CRUD + roster)
- **Professors**: `/professors` (CRUD + teaching schedule)
- **Enrollments**: `/enrollments` (CRUD + grade management)

## Business Rules Implemented

1. **Student Management**
   - Email uniqueness across all students
   - Year validation (1-6)
   - GPA validation (0.0-4.0)
   - Automatic GPA recalculation on grade updates

2. **Course Management**
   - Course code uniqueness
   - Professor must exist before course creation
   - Capacity limits enforced
   - Current enrollment tracking

3. **Professor Management**
   - Email uniqueness across all professors
   - Cannot delete if assigned to courses
   - Department and hire date tracking

4. **Enrollment System**
   - No duplicate enrollments
   - Capacity checking before enrollment
   - Grade validation (A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F, W, I)
   - Withdrawal handling (W grade)

## Technical Features

### FastAPI Benefits
- **High Performance**: Built on Starlette and Pydantic
- **Automatic Validation**: Request/response validation
- **Type Hints**: Full Python type support
- **Async Support**: Non-blocking I/O operations

### Data Validation
- **Pydantic Models**: Comprehensive input validation
- **Regex Patterns**: Email and grade format validation
- **Range Validation**: Numeric field constraints
- **Custom Validators**: Business rule enforcement

### Error Handling
- **HTTP Status Codes**: Proper REST status codes
- **Detailed Error Messages**: Clear error descriptions
- **Validation Errors**: Structured validation failure responses

## Getting Started

### Quick Start
1. **Clone/Download** the project files
2. **Run startup script**:
   - Unix/Mac: `./start.sh`
   - Windows: `start.bat`
3. **Access API** at `http://localhost:8000`
4. **View documentation** at `http://localhost:8000/docs`

### Manual Setup
1. Create virtual environment: `python -m venv venv`
2. Activate: `source venv/bin/activate` (Unix) or `venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python main.py`

### Testing
- **Interactive Testing**: Use the `/docs` endpoint
- **Script Testing**: Run `python test_api.py` (requires server running)
- **Manual Testing**: Use cURL, Postman, or similar tools

## API Usage Examples

### Create Professor
```bash
curl -X POST "http://localhost:8000/professors" \
  -H "Content-Type: application/json" \
  -d '{"name": "Dr. Smith", "email": "smith@edu", "department": "CS", "hire_date": "2020-01-15"}'
```

### Create Course
```bash
curl -X POST "http://localhost:8000/courses" \
  -H "Content-Type: application/json" \
  -d '{"name": "Programming", "code": "CS101", "credits": 3, "professor_id": "prof_id", "max_capacity": 30}'
```

### Enroll Student
```bash
curl -X POST "http://localhost:8000/enrollments" \
  -H "Content-Type: application/json" \
  -d '{"student_id": "student_id", "course_id": "course_id"}'
```

## Future Enhancement Opportunities

### Immediate Improvements
- **Database Persistence**: SQLite, PostgreSQL, or MongoDB integration
- **Authentication**: JWT tokens, OAuth, or session-based auth
- **Rate Limiting**: API usage throttling
- **Logging**: Request/response logging and monitoring

### Advanced Features
- **Search & Filtering**: Advanced query capabilities
- **Pagination**: Large dataset handling
- **File Uploads**: Document management
- **Notifications**: Email/SMS alerts
- **Reporting**: Analytics and reporting endpoints

### Infrastructure
- **Docker**: Containerization
- **Testing**: Unit and integration tests
- **CI/CD**: Automated deployment pipeline
- **Monitoring**: Health checks and metrics

## Conclusion

This University Course Management System provides a solid foundation for managing academic operations with a clean, maintainable codebase. The FastAPI framework ensures high performance and excellent developer experience, while the comprehensive business logic handles real-world academic scenarios.

The system is ready for immediate use and can be easily extended with additional features as requirements evolve.
