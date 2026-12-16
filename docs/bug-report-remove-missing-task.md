# Bug Report

**Title:** Removing a missing task reports success

**Environment:**
- Python version: 3.12.3
- Commit / version: main (e8b0c5d)
- Operating system: Windows

**Steps to reproduce:**
1. Create a task list containing "Read".
2. Try to remove "Practice".

**Expected result:** The function returns False and the list remains unchanged.

**Actual result:** The function returns True even though no task was removed.

**Evidence:** Before the fix, 3 tests failed (3 failed, 18 passed). After the fix, all 21 tests passed.

**Severity / impact:** A caller may tell the user a task was removed when it was not.

## Fix
Changed `return True` to `return False` in the `if title not in tasks` branch of `remove_task`.

## Regression tests
- `test_remove_missing_task_returns_false`
- `test_remove_existing_task_removes_it_and_returns_true`