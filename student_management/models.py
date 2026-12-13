"""Data models for StudentManagement."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Student:
    """Represents a student record and course grades."""

    student_id: str
    name: str
    email: str
    major: str
    grades: dict[str, float] = field(default_factory=dict)

    @property
    def gpa(self) -> float:
        """Return the unweighted average grade across recorded courses."""
        if not self.grades:
            return 0.0
        return round(sum(self.grades.values()) / len(self.grades), 2)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the student record to a JSON-compatible dictionary."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "major": self.major,
            "grades": dict(self.grades),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Student:
        """Deserialize a Student instance from a dictionary."""
        return cls(
            student_id=str(data["student_id"]),
            name=str(data["name"]),
            email=str(data["email"]),
            major=str(data["major"]),
            grades={str(k): float(v) for k, v in data.get("grades", {}).items()},
        )
