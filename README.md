# MiniTask – Task Management System

## 1. Project Overview

MiniTask is a simple Python-based task management application that allows users to manage their daily tasks through basic task operations.

The project was developed to practice Python programming, software testing, Git version control, and GitHub collaboration.

## 2. Features

- Add new tasks.
- Validate task titles.
- Reject duplicate task titles.
- Remove existing tasks.
- Count the total number of tasks.
- Search for tasks using keywords.
- Case-insensitive task searching.

## 3. Technologies Used

- Python
- PyTest
- Git
- Git Branching and Merging
- GitHub (Issues and Pull Requests)

## 4. Project Structure

```text
MiniTask/
│
├── .github/
│   └── pull_request_template.md
├── docs/
│   ├── bug-report-remove-missing-task.md
│   └── pull-request-1.md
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

**Final Test Result: 24 Passed**

The tests cover:
- Adding tasks.
- Validating task titles.
- Rejecting duplicate task titles.
- Removing tasks.
- Counting tasks.
- Searching tasks.
- Empty and invalid inputs.
- Case-insensitive searching.
- Regression tests for the `remove_task` defect.

## 9. Git Workflow

The project uses feature branches to organize development:

- `feature/task-search`
- `feature/task-message`
- `feature/pytest-testing`
- `fix/remove-missing-task`
- `feature/reject-duplicate-tasks`

All completed features and fixes were merged into the `main` branch.

Merge conflicts were also resolved during development.

## 10. Project Status

The project has successfully passed its final automated tests and Git review.

## 11. Bug Fix Workflow (Week 7)

A defect in `remove_task` (it returned `True` for a missing task) was handled with a disciplined bug-fix cycle:

1. Reproduce the defect.
2. Write a test that fails because of the defect.
3. Fix the code with the smallest change.
4. Run the new test and the full test suite.
5. Commit the fix and the regression tests.

Result: before the fix 3 tests failed, after the fix all tests passed.
Details: `docs/bug-report-remove-missing-task.md`.

## 12. GitHub Workflow (Week 8)

- Issue #1: Reject duplicate task titles.
- Branch: `feature/reject-duplicate-tasks`.
- Pull Request #2 with a description and review comments.
- The PR was merged into `main` and closed the issue automatically.

Pull request details: `docs/pull-request-1.md`.