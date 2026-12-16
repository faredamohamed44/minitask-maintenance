
import pytest

from minitask import add_task, count_tasks, remove_task, search_tasks




def test_add_task_stores_title():
    tasks = []

    add_task(tasks, "Read chapter 1")

    assert tasks == ["Read chapter 1"]


def test_count_tasks_returns_number_of_tasks():
    tasks = ["Read", "Practice"]

    assert count_tasks(tasks) == 2


def test_remove_existing_task_returns_true():
    tasks = ["Read", "Practice"]

    result = remove_task(tasks, "Read")

    assert result is True
    assert tasks == ["Practice"]




def test_count_tasks_with_empty_list():
    tasks = []

    assert count_tasks(tasks) == 0


def test_remove_task_from_empty_list():
    tasks = []

    result = remove_task(tasks, "Read")

    assert result is False
    assert tasks == []


def test_search_tasks_with_no_matching_keyword():
    tasks = ["Read", "Practice"]

    result = search_tasks(tasks, "Python")

    assert result == []




def test_add_task_rejects_empty_title():
    tasks = []

    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, "")


def test_add_task_rejects_spaces_only_title():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "   ")


def test_add_task_trims_outer_spaces():
    tasks = []

    add_task(tasks, "  Read  ")

    assert tasks == ["Read"]



@pytest.mark.parametrize("title, expected", [
    ("Read", "Read"),
    ("  Practice  ", "Practice"),
    ("Submit project", "Submit project"),
    ("Learn Python", "Learn Python"),
])
def test_add_task_normalizes_title(title, expected):
    tasks = []

    add_task(tasks, title)

    assert tasks == [expected]




@pytest.fixture
def sample_tasks():
    return ["Read chapter 1", "Practice Python", "Review notes"]


def test_count_tasks_uses_fixture(sample_tasks):
    assert count_tasks(sample_tasks) == 3


def test_search_tasks_is_case_insensitive(sample_tasks):
    result = search_tasks(sample_tasks, "python")

    assert result == ["Practice Python"]




def test_count_tasks_with_one_task():
    tasks = ["Read"]

    assert count_tasks(tasks) == 1


def test_count_tasks_with_three_tasks():
    tasks = ["Read", "Practice", "Review"]

    assert count_tasks(tasks) == 3

    
# Additional Tests

def test_remove_non_existing_task_returns_false():
    tasks = ["Read", "Practice"]

    result = remove_task(tasks, "Sleep")

    assert result is False
    assert tasks == ["Read", "Practice"]


def test_search_tasks_returns_all_matching_tasks():
    tasks = [
        "Learn Python",
        "Practice JavaScript",
        "Read Python documentation",
        "Study HTML"
    ]

    result = search_tasks(tasks, "Python")

    assert result == [
        "Learn Python",
        "Read Python documentation"
    ]



def test_remove_missing_task_returns_false():
    tasks = ["Read"]

    result = remove_task(tasks, "Practice")

    assert result is False
    assert tasks == ["Read"]


def test_remove_existing_task_removes_it_and_returns_true():
    tasks = ["Read", "Practice"]

    result = remove_task(tasks, "Practice")

    assert result is True
    assert tasks == ["Read"]


# Week 8: Feature tests (Issue #1 - Reject duplicate task titles)

def test_add_task_rejects_duplicate_title():
    tasks = ["Read"]

    with pytest.raises(ValueError, match="already exists"):
        add_task(tasks, "Read")

    assert tasks == ["Read"]


def test_add_task_rejects_duplicate_title_after_trimming():
    tasks = ["Read"]

    with pytest.raises(ValueError):
        add_task(tasks, "  Read  ")

    assert tasks == ["Read"]


def test_add_task_allows_different_title():
    tasks = ["Read"]

    add_task(tasks, "Practice")

    assert tasks == ["Read", "Practice"]
