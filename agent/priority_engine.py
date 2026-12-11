
def calculate_priority(task):
    difficulty = task["difficulty"]
    days_left = task["days_left"]

    urgency = 6 - min(days_left, 5)

    priority = (difficulty * 2) + urgency

    return priority


def rank_tasks(tasks):
    return sorted(
        tasks,
        key=calculate_priority,
        reverse=True
    )
