

def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    tasks.append(title.strip())
    return tasks



def count_tasks(tasks):
    return len(tasks)


def remove_task(tasks, title):
    if title not in tasks:
        return False

    tasks.remove(title)
    return True


def search_tasks(tasks, keyword):
    return [
        task for task in tasks
        if keyword.lower() in task.lower()
    ]



if __name__ == "__main__":
    tasks = []

    add_task(tasks, "Read chapter 1")
    add_task(tasks, "Practice Python")

    print(tasks)
    print("Tasks number:", count_tasks(tasks))

    remove_task(tasks, "Read chapter 1")

    print("After removing:", tasks)
