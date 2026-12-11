
def mark_completed(tasks, task_number):
    index = task_number - 1

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number!")


def get_pending_tasks(tasks):
    pending = []

    for task in tasks:
        if not task.get("completed", False):
            pending.append(task)

    return pending


def get_completed_tasks(tasks):
    completed = []

    for task in tasks:
        if task.get("completed", False):
            completed.append(task)

    return completed
