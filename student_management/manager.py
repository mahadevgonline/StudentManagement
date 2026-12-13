"""Core management operations and JSON persistence for students."""

from __future__ import annotations

import json
from pathlib import Path

from .models import Student


class StudentManager:
    """Manages student CRUD operations, grade recording, and file storage."""

    def __init__(self, storage_path: str | Path = "data/students.json") -> None:
        self.storage_path = Path(storage_path)
        self._students: dict[str, Student] = {}
        if self.storage_path.exists():
            self.load()

    def add_student(self, student: Student) -> Student:
        """Register a new student; raises ValueError if invalid or duplicate."""
        if not student.student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        if not student.name.strip():
            raise ValueError("Student name cannot be empty.")
        if student.student_id in self._students:
            raise ValueError(f"Student ID '{student.student_id}' already exists.")
        self._students[student.student_id] = student
        self.save()
        return student

    def get_student(self, student_id: str) -> Student:
        """Retrieve a student by ID; raises KeyError if not found."""
        if student_id not in self._students:
            raise KeyError(f"Student ID '{student_id}' not found.")
        return self._students[student_id]

    def update_student(
        self,
        student_id: str,
        *,
        name: str | None = None,
        email: str | None = None,
        major: str | None = None,
    ) -> Student:
        """Update mutable student profile fields."""
        student = self.get_student(student_id)
        if name is not None:
            student.name = name
        if email is not None:
            student.email = email
        if major is not None:
            student.major = major
        self.save()
        return student

    def remove_student(self, student_id: str) -> Student:
        """Delete a student record by ID and return the removed record."""
        student = self.get_student(student_id)
        del self._students[student_id]
        self.save()
        return student

    def record_grade(self, student_id: str, course: str, grade: float) -> Student:
        """Record or update a course grade (0.0 - 4.0 scale)."""
        if not 0.0 <= grade <= 4.0:
            raise ValueError("Grade must be between 0.0 and 4.0.")
        student = self.get_student(student_id)
        student.grades[course] = round(float(grade), 2)
        self.save()
        return student

    def list_students(self) -> list[Student]:
        """Return all students sorted by student_id."""
        return sorted(self._students.values(), key=lambda s: s.student_id)

    def search_by_name(self, query: str) -> list[Student]:
        """Return students whose name contains the query (case-insensitive)."""
        needle = query.strip().lower()
        if not needle:
            return []
        return [s for s in self.list_students() if needle in s.name.lower()]

    def get_honor_roll(self, min_gpa: float = 3.5) -> list[Student]:
        """Return students with GPA greater than or equal to min_gpa."""
        return [s for s in self.list_students() if s.grades and s.gpa >= min_gpa]

    def save(self) -> None:
        """Persist student records to JSON storage."""
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        payload = [s.to_dict() for s in self.list_students()]
        self.storage_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def load(self) -> None:
        """Load student records from JSON storage."""
        raw = json.loads(self.storage_path.read_text(encoding="utf-8"))
        self._students = {
            item["student_id"]: Student.from_dict(item) for item in raw
        }
