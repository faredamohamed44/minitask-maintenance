# PR: Reject duplicate task titles

## Purpose
Prevent the same task from being added twice, so task lists stay clean.

## Changes
- `add_task` now trims the title once and raises `ValueError("Task already exists")` if it is already in the list.
- Added three tests: duplicate rejected, duplicate rejected after trimming, different title accepted.

## Tests
- [x] `python -m pytest -v` (24 passed)
- [x] New regression test added when applicable

## Risk / notes
Behavior change: adding a duplicate title now raises ValueError instead of silently adding it.

Closes #1