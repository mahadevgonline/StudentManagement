"""Command-line interface for StudentManagement."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from .manager import StudentManager
from .models import Student


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="student-management",
        description="Manage student records, course grades, and GPAs.",
    )
    parser.add_argument(
        "--db",
        default="data/students.json",
        help="Path to the JSON storage file (default: data/students.json)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_cmd = subparsers.add_parser("add", help="Add a new student")
    add_cmd.add_argument("--id", required=True, dest="student_id", help="Student ID")
    add_cmd.add_argument("--name", required=True, help="Full name")
    add_cmd.add_argument("--email", required=True, help="Email address")
    add_cmd.add_argument("--major", required=True, help="Academic major")

    grade_cmd = subparsers.add_parser("grade", help="Record a course grade")
    grade_cmd.add_argument("--id", required=True, dest="student_id", help="Student ID")
    grade_cmd.add_argument("--course", required=True, help="Course code or name")
    grade_cmd.add_argument("--score", required=True, type=float, help="Grade (0.0-4.0)")

    list_cmd = subparsers.add_parser("list", help="List all students")
    list_cmd.add_argument("--major", default=None, help="Filter by major")

    remove_cmd = subparsers.add_parser("remove", help="Remove a student")
    remove_cmd.add_argument("--id", required=True, dest="student_id", help="Student ID")

    search_cmd = subparsers.add_parser("search", help="Search students by name")
    search_cmd.add_argument("--query", required=True, help="Substring of student name")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    manager = StudentManager(args.db)

    if args.command == "add":
        student = manager.add_student(
            Student(
                student_id=args.student_id,
                name=args.name,
                email=args.email,
                major=args.major,
            )
        )
        print(f"Added {student.student_id}: {student.name} ({student.major})")
    elif args.command == "grade":
        student = manager.record_grade(args.student_id, args.course, args.score)
        print(
            f"Recorded {args.course}={args.score:.2f} for {student.name}; GPA={student.gpa:.2f}"
        )
    elif args.command == "list":
        students = manager.list_students()
        if args.major:
            students = [s for s in students if s.major.lower() == args.major.lower()]
        if not students:
            print("No students found.")
        else:
            for s in students:
                print(
                    f"{s.student_id} | {s.name} | {s.major} | {s.email} | GPA: {s.gpa:.2f}"
                )
    elif args.command == "remove":
        removed = manager.remove_student(args.student_id)
        print(f"Removed {removed.student_id}: {removed.name}")
    elif args.command == "search":
        matches = manager.search_by_name(args.query)
        if not matches:
            print("No matching students found.")
        else:
            for s in matches:
                print(f"{s.student_id} | {s.name} | {s.major} | GPA: {s.gpa:.2f}")

    return 0
