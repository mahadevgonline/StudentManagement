"""Unit tests for StudentManagement."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from student_management import Student, StudentManager
from student_management.cli import main as cli_main


class StudentManagementTests(unittest.TestCase):
    """Tests core model, persistence, and CLI behavior."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp.name) / "students.json"
        self.manager = StudentManager(self.db_path)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_add_and_get_student(self) -> None:
        student = Student("S001", "Alice Johnson", "alice@example.edu", "CS")
        self.manager.add_student(student)
        fetched = self.manager.get_student("S001")
        self.assertEqual(fetched.name, "Alice Johnson")
        self.assertEqual(fetched.gpa, 0.0)

    def test_duplicate_student_raises(self) -> None:
        student = Student("S001", "Alice Johnson", "alice@example.edu", "CS")
        self.manager.add_student(student)
        with self.assertRaises(ValueError):
            self.manager.add_student(student)

    def test_record_grade_and_persistence(self) -> None:
        self.manager.add_student(
            Student("S002", "Bob Smith", "bob@example.edu", "Math")
        )
        self.manager.record_grade("S002", "MATH101", 3.8)
        self.manager.record_grade("S002", "CS101", 3.6)

        reloaded = StudentManager(self.db_path)
        bob = reloaded.get_student("S002")
        self.assertEqual(bob.gpa, 3.7)

    def test_invalid_grade_raises(self) -> None:
        self.manager.add_student(
            Student("S003", "Cara Lee", "cara@example.edu", "Physics")
        )
        with self.assertRaises(ValueError):
            self.manager.record_grade("S003", "PHYS101", 4.5)

    def test_cli_workflow(self) -> None:
        rc = cli_main(
            [
                "--db",
                str(self.db_path),
                "add",
                "--id",
                "S010",
                "--name",
                "Dana Kim",
                "--email",
                "dana@example.edu",
                "--major",
                "Biology",
            ]
        )
        self.assertEqual(rc, 0)
        reloaded = StudentManager(self.db_path)
        self.assertEqual(reloaded.get_student("S010").major, "Biology")

    def test_search_and_honor_roll(self) -> None:
        self.manager.add_student(Student("S020", "Elena Cruz", "elena@example.edu", "CS"))
        self.manager.add_student(Student("S021", "Frank Wu", "frank@example.edu", "Art"))
        self.manager.record_grade("S020", "CS201", 3.9)
        self.manager.record_grade("S021", "ART101", 3.1)

        matches = self.manager.search_by_name("elena")
        self.assertEqual([s.student_id for s in matches], ["S020"])

        honors = self.manager.get_honor_roll(3.5)
        self.assertEqual([s.student_id for s in honors], ["S020"])

    def test_empty_student_id_or_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.manager.add_student(Student("  ", "Valid Name", "v@example.edu", "CS"))
        with self.assertRaises(ValueError):
            self.manager.add_student(Student("S099", "  ", "v@example.edu", "CS"))


if __name__ == "__main__":
    unittest.main()
