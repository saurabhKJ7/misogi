#!/usr/bin/env python3
"""
Test script for the University Course Management System API
This script demonstrates the basic functionality of the API
"""

import requests
import json
from datetime import date

# API base URL
BASE_URL = "http://localhost:8000"

def test_api():
    """Test the API endpoints with sample data"""
    
    print("Testing University Course Management System API")
    print("=" * 50)
    
    # Test health check
    print("\n1. Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✓ Health check passed")
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to API. Make sure the server is running on http://localhost:8000")
        return
    
    # Test professor creation
    print("\n2. Creating a professor...")
    professor_data = {
        "name": "Dr. John Smith",
        "email": "john.smith@university.edu",
        "department": "Computer Science",
        "hire_date": "2020-01-15"
    }
    
    response = requests.post(f"{BASE_URL}/professors", json=professor_data)
    if response.status_code == 201:
        professor = response.json()
        professor_id = professor["id"]
        print(f"✓ Professor created: {professor['name']} (ID: {professor_id})")
    else:
        print(f"✗ Failed to create professor: {response.status_code}")
        print(response.text)
        return
    
    # Test course creation
    print("\n3. Creating a course...")
    course_data = {
        "name": "Introduction to Programming",
        "code": "CS101",
        "credits": 3,
        "professor_id": professor_id,
        "max_capacity": 30
    }
    
    response = requests.post(f"{BASE_URL}/courses", json=course_data)
    if response.status_code == 201:
        course = response.json()
        course_id = course["id"]
        print(f"✓ Course created: {course['name']} (ID: {course_id})")
    else:
        print(f"✗ Failed to create course: {response.status_code}")
        print(response.text)
        return
    
    # Test student creation
    print("\n4. Creating a student...")
    student_data = {
        "name": "Jane Doe",
        "email": "jane.doe@student.university.edu",
        "major": "Computer Science",
        "year": 2,
        "gpa": 3.5
    }
    
    response = requests.post(f"{BASE_URL}/students", json=student_data)
    if response.status_code == 201:
        student = response.json()
        student_id = student["id"]
        print(f"✓ Student created: {student['name']} (ID: {student_id})")
    else:
        print(f"✗ Failed to create student: {response.status_code}")
        print(response.text)
        return
    
    # Test enrollment
    print("\n5. Enrolling student in course...")
    enrollment_data = {
        "student_id": student_id,
        "course_id": course_id
    }
    
    response = requests.post(f"{BASE_URL}/enrollments", json=enrollment_data)
    if response.status_code == 201:
        enrollment = response.json()
        print(f"✓ Student enrolled successfully")
    else:
        print(f"✗ Failed to enroll student: {response.status_code}")
        print(response.text)
        return
    
    # Test grade update
    print("\n6. Updating student grade...")
    grade_data = {
        "grade": "A"
    }
    
    response = requests.put(f"{BASE_URL}/enrollments/{student_id}/{course_id}", json=grade_data)
    if response.status_code == 200:
        updated_enrollment = response.json()
        print(f"✓ Grade updated to: {updated_enrollment['grade']}")
    else:
        print(f"✗ Failed to update grade: {response.status_code}")
        print(response.text)
        return
    
    # Test getting student courses
    print("\n7. Getting student's enrolled courses...")
    response = requests.get(f"{BASE_URL}/students/{student_id}/courses")
    if response.status_code == 200:
        courses = response.json()
        print(f"✓ Student is enrolled in {len(courses)} course(s)")
        for course in courses:
            print(f"  - {course['name']} (Grade: {course.get('grade', 'N/A')})")
    else:
        print(f"✗ Failed to get student courses: {response.status_code}")
    
    # Test getting course roster
    print("\n8. Getting course roster...")
    response = requests.get(f"{BASE_URL}/courses/{course_id}/students")
    if response.status_code == 200:
        students = response.json()
        print(f"✓ Course has {len(students)} enrolled student(s)")
        for student in students:
            print(f"  - {student['name']} (Grade: {student.get('grade', 'N/A')})")
    else:
        print(f"✗ Failed to get course roster: {response.status_code}")
    
    # Test getting all entities
    print("\n9. Testing GET endpoints...")
    
    # Get all students
    response = requests.get(f"{BASE_URL}/students")
    if response.status_code == 200:
        students = response.json()
        print(f"✓ Total students: {len(students)}")
    
    # Get all courses
    response = requests.get(f"{BASE_URL}/courses")
    if response.status_code == 200:
        courses = response.json()
        print(f"✓ Total courses: {len(courses)}")
    
    # Get all professors
    response = requests.get(f"{BASE_URL}/professors")
    if response.status_code == 200:
        professors = response.json()
        print(f"✓ Total professors: {len(professors)}")
    
    # Get all enrollments
    response = requests.get(f"{BASE_URL}/enrollments")
    if response.status_code == 200:
        enrollments = response.json()
        print(f"✓ Total enrollments: {len(enrollments)}")
    
    print("\n" + "=" * 50)
    print("API testing completed successfully!")
    print(f"API documentation available at: {BASE_URL}/docs")

if __name__ == "__main__":
    test_api()
