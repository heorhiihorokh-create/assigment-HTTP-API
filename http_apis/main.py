import json
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from http_apis.models.course import Course
from http_apis.models.lecturer import Lecturer
from http_apis.models.student import Student

import strawberry
from strawberry.fastapi import GraphQLRouter


app = FastAPI()

# Read JSON data and convert to Pydantic objects
with open("http_apis/data/courses.json", "r", encoding="utf-8") as f:
    courses_data = json.load(f)
    courses = [Course(**course) for course in courses_data]

with open("http_apis/data/lecturers.json", "r", encoding="utf-8") as f:
    lecturers_data = json.load(f)
    lecturers = [Lecturer(**lecturer) for lecturer in lecturers_data]

with open("http_apis/data/students.json", "r", encoding="utf-8") as f:
    students_data = json.load(f)
    students = [Student(**student) for student in students_data]


@app.get("/")
def read_root():
    return {"message": "Hello world"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}


# -------------------------
# Course routes
# -------------------------

@app.get(
    "/mct/courses",
    tags=["Course"],
    summary="Get all courses",
    description="Return all the courses of MCT",
    response_model=List[Course],
)
def get_all_courses():
    return courses


@app.get(
    "/mct/courses/track/{track}",
    tags=["Course"],
    summary="Get all courses by track",
    description="Return all the courses by a track",
    response_model=List[Course],
)
def get_all_courses_by_track(track: str):
    normalized_track = track.lower().replace("-", " ")
    result = []

    for course in courses:
        if course.tracks:
            for t in course.tracks:
                if t.lower() == normalized_track:
                    result.append(course)
                    break

    return result


@app.get(
    "/mct/courses/name/{name}",
    tags=["Course"],
    summary="Get course by name",
    description="Return one course by name",
    response_model=List[Course],
)
def get_course_by_name(name: str):
    normalized_name = name.lower()
    return [course for course in courses if normalized_name in course.title.lower()]


@app.post(
    "/mct/courses/",
    tags=["Course"],
    summary="Create new course",
    description="Create a new course",
    status_code=201,
    response_model=Course,
)
def create_course(course: Course):
    courses.append(course)
    return course


@app.put(
    "/mct/courses/{course_id}",
    tags=["Course"],
    summary="Update course",
    description="Update an existing course",
    response_model=Course,
)
def update_course(course_id: int, updated_course: Course):
    if course_id < 0 or course_id >= len(courses):
        raise HTTPException(status_code=404, detail="Course not found")

    courses[course_id] = updated_course
    return updated_course


@app.delete(
    "/mct/courses/{course_id}",
    tags=["Course"],
    summary="Delete course",
    description="Delete a course",
)
def delete_course(course_id: int):
    if course_id < 0 or course_id >= len(courses):
        raise HTTPException(status_code=404, detail="Course not found")

    deleted_course = courses.pop(course_id)
    return {
        "message": "Course deleted successfully",
        "deleted": deleted_course,
    }


# -------------------------
# Lecturer routes
# -------------------------

@app.get(
    "/mct/lecturers",
    tags=["Lecturer"],
    summary="Get all lecturers",
    description="Return all lecturers of MCT",
    response_model=List[Lecturer],
)
def get_all_lecturers():
    return lecturers


@app.get(
    "/mct/lecturers/track/{track}",
    tags=["Lecturer"],
    summary="Get all lecturers by track",
    description="Return all lecturers by track",
    response_model=List[Lecturer],
)
def get_all_lecturers_by_track(track: str):
    normalized_track = track.lower().replace("-", " ")
    return [lecturer for lecturer in lecturers if lecturer.track.lower() == normalized_track]


@app.get(
    "/mct/lecturers/name/{name}",
    tags=["Lecturer"],
    summary="Get lecturer by name",
    description="Return one lecturer by name",
    response_model=List[Lecturer],
)
def get_lecturer_by_name(name: str):
    normalized_name = name.lower()
    return [lecturer for lecturer in lecturers if normalized_name in lecturer.name.lower()]


@app.post(
    "/mct/lecturers/",
    tags=["Lecturer"],
    summary="Create lecturer",
    description="Create a new lecturer",
    status_code=201,
    response_model=Lecturer,
)
def create_lecturer(lecturer: Lecturer):
    lecturers.append(lecturer)
    return lecturer


@app.put(
    "/mct/lecturers/{lecturer_id}",
    tags=["Lecturer"],
    summary="Update lecturer",
    description="Update an existing lecturer",
    response_model=Lecturer,
)
def update_lecturer(lecturer_id: int, updated_lecturer: Lecturer):
    if lecturer_id < 0 or lecturer_id >= len(lecturers):
        raise HTTPException(status_code=404, detail="Lecturer not found")

    lecturers[lecturer_id] = updated_lecturer
    return updated_lecturer


@app.delete(
    "/mct/lecturers/{lecturer_id}",
    tags=["Lecturer"],
    summary="Delete lecturer",
    description="Delete a lecturer",
)
def delete_lecturer(lecturer_id: int):
    if lecturer_id < 0 or lecturer_id >= len(lecturers):
        raise HTTPException(status_code=404, detail="Lecturer not found")

    deleted_lecturer = lecturers.pop(lecturer_id)
    return {
        "message": "Lecturer deleted successfully",
        "deleted": deleted_lecturer,
    }


# -------------------------
# Student routes
# -------------------------

@app.get(
    "/mct/students",
    tags=["Student"],
    summary="Get all students",
    description="Return all students of MCT",
    response_model=List[Student],
)
def get_all_students():
    return students


@app.get(
    "/mct/students/name/{name}",
    tags=["Student"],
    summary="Get student by name",
    description="Return one student by name",
    response_model=List[Student],
)
def get_student_by_name(name: str):
    normalized_name = name.lower()
    return [student for student in students if normalized_name in student.name.lower()]


@app.get(
    "/mct/students/track/{track}",
    tags=["Student"],
    summary="Get all students by track",
    description="Return all students by track",
    response_model=List[Student],
)
def get_all_students_by_track(track: str):
    normalized_track = track.lower().replace("-", " ")
    return [student for student in students if student.track.lower() == normalized_track]


@app.post(
    "/mct/students/",
    tags=["Student"],
    summary="Create student",
    description="Create a new student",
    status_code=201,
    response_model=Student,
)
def create_student(student: Student):
    students.append(student)
    return student


@app.put(
    "/mct/students/{student_id}",
    tags=["Student"],
    summary="Update student",
    description="Update an existing student",
    response_model=Student,
)
def update_student(student_id: int, updated_student: Student):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    students[student_id] = updated_student
    return updated_student


@app.delete(
    "/mct/students/{student_id}",
    tags=["Student"],
    summary="Delete student",
    description="Delete a student",
)
def delete_student(student_id: int):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    deleted_student = students.pop(student_id)
    return {
        "message": "Student deleted successfully",
        "deleted": deleted_student,
    }


# -------------------------
# GraphQL types
# -------------------------

@strawberry.experimental.pydantic.type(model=Lecturer, all_fields=True)
class LecturerType:
    pass


@strawberry.experimental.pydantic.type(model=Course, all_fields=True)
class CourseType:
    pass


@strawberry.experimental.pydantic.type(model=Student, all_fields=True)
class StudentType:
    pass


# -------------------------
# GraphQL Types
# -------------------------

@strawberry.experimental.pydantic.type(model=Lecturer, all_fields=True)
class LecturerType:
    pass


@strawberry.experimental.pydantic.type(model=Course, all_fields=True)
class CourseType:
    pass


@strawberry.experimental.pydantic.type(model=Student, all_fields=True)
class StudentType:
    pass


# -------------------------
# Query
# -------------------------

@strawberry.type
class Query:

    @strawberry.field
    def lecturers(self) -> List[LecturerType]:
        return lecturers

    @strawberry.field
    def courses(self) -> List[CourseType]:
        return courses

    @strawberry.field
    def students(self) -> List[StudentType]:
        return students


# -------------------------
# Mutation
# -------------------------

@strawberry.type
class Mutation:

    @strawberry.mutation
    def create_student(self, name: str, track: str, semester: int) -> StudentType:
        new_student = Student(name=name, track=track, semester=semester, courses=[])
        students.append(new_student)
        return new_student

    @strawberry.mutation
    def create_course(
        self,
        title: str,
        description: Optional[str],
        semester: int,
        pillar: str
    ) -> CourseType:

        new_course = Course(
            title=title,
            description=description,
            semester=semester,
            pillar=pillar,
            tags=[],
            tracks=[],
            lecturers=[],
            students=[]
        )

        courses.append(new_course)
        return new_course


# -------------------------
# Schema
# -------------------------

schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(schema)

app.include_router(graphql_app, prefix="/graphql")