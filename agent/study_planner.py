def calculate_study_time(daily_hours, number_of_tasks):
    if number_of_tasks == 0:
        return 0

    hours_per_task = daily_hours / number_of_tasks

    return hours_per_task
def calculate_task_weight(task):
    difficulty = task["difficulty"]
    days_left = max(1, task["days_left"])

    weight = difficulty + (1 / days_left)

    return weight
def create_study_plan(tasks, daily_hours):
    total_weight = 0

    for task in tasks:
        total_weight += calculate_task_weight(task)

    if total_weight == 0:
        return []

    study_plan = []

    for task in tasks:
        weight = calculate_task_weight(task)

        allocated_hours = (weight / total_weight) * daily_hours

        study_plan.append({
            "subject": task["subject"],
            "topic": task["topic"],
            "hours": round(allocated_hours, 2)
        })

    return study_plan