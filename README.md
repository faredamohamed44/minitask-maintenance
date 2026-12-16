# MiniTask – Task Management System

## 1. Project Overview

MiniTask is a simple Python-based task management application that allows users to manage their daily tasks through basic task operations.

The project was developed to practice Python programming, software testing, and Git version control.

## 2. Features

- Add new tasks.
- Validate task titles.
- Remove existing tasks.
- Count the total number of tasks.
- Search for tasks using keywords.
- Case-insensitive task searching.

## 3. Technologies Used

- Python
- PyTest
- Git
- Git Branching and Merging

## 4. Project Structure

```text
MiniTask/
│
├── minitask.py
├── test_minitask.py
├── .gitignore
└── README.md
```

## 5. Requirements

- Python 3
- PyTest

## 6. How to Run

Run the application using:

```bash
python minitask.py
```

## 7. How to Run Tests

Run all tests using:

```bash
python -m pytest -v
```

## 8. Testing Results

The project includes automated tests using PyTest.

**Final Test Result: 19 Passed**

The tests cover:
- Adding tasks.
- Validating task titles.
- Removing tasks.
- Counting tasks.
- Searching tasks.
- Empty and invalid inputs.
- Case-insensitive searching.

## 9. Git Workflow

The project uses feature branches to organize development:

- `feature/task-search`
- `feature/task-message`
- `feature/pytest-testing`

All completed features were merged into the `main` branch.

Merge conflicts were also resolved during development.

## 10. Project Status

The project has successfully passed its final automated tests and Git review.


## 7. Bug Fix Workflow (Week 7)

A defect in `remove_task` (returned `True` for a missing task) was reproduced with a failing test, fixed with the smallest change, and covered by regression tests.
Details: `docs/bug-report-remove-missing-task.md`.

## 8. GitHub Workflow (Week 8)

- Issue #1: Reject duplicate task titles
- Branch: `feature/reject-duplicate-tasks`
- Pull Request #2 with a description and review comments
- The PR was merged into `main` and closed the issue automatically

Run tests with:

    python -m pytest -v

Current result: 24 passed.
