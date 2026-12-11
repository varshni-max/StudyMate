from agent.task_manager import (
    mark_completed,
    get_pending_tasks,
    get_completed_tasks
)

tasks = [
    {"subject": "Maths", "topic": "Integrals", "completed": False},
    {"subject": "Physics", "topic": "Semiconductors", "completed": False}
]

mark_completed(tasks, 1)

print("Pending:", get_pending_tasks(tasks))
print("Completed:", get_completed_tasks(tasks))
