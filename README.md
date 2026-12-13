# StudentManagement

A Python project for managing student records, course grades, and GPA calculations with JSON persistence and a CLI interface.

## Project Structure

```text
StudentManagement/
├── .gitignore
├── pyproject.toml
├── README.md
├── main.py
├── student_management/
│   ├── __init__.py
│   ├── models.py
│   ├── manager.py
│   └── cli.py
└── tests/
    └── test_student_management.py
```

## Running the Application

Run a quick CLI command:

```bash
python main.py --help
```

Run the unit test suite:

```bash
python -m unittest discover -s tests -v
```
