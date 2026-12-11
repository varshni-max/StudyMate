from agent.task_manager import get_pending_tasks
from agent.priority_engine import rank_tasks
def choose_next_task(tasks):
    ranked_tasks = analyse_tasks(tasks)

    if not ranked_tasks:
        return None

    next_task = ranked_tasks[0]

    return next_task


def analyse_tasks(tasks):
    pending_tasks = get_pending_tasks(tasks)

    if not pending_tasks:
        return []

    ranked_tasks = rank_tasks(pending_tasks)

    return ranked_tasks
def explain_decision(task):
    difficulty = task["difficulty"]
    days_left = task["days_left"]

    reasons = []

    if difficulty >= 4:
        reasons.append("This topic is difficult.")

    if days_left <= 3:
        reasons.append("The deadline is approaching.")

    if not reasons:
        reasons.append("This task has the highest priority among pending tasks.")

    return " ".join(reasons)