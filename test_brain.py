from agent.agent_brain import choose_next_task

tasks = [
    {
        "subject": "Maths",
        "topic": "Integrals",
        "difficulty": 5,
        "days_left": 2,
        "completed": False
    },
    {
        "subject": "Physics",
        "topic": "Semiconductors",
        "difficulty": 2,
        "days_left": 7,
        "completed": False
    }
]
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

recommendation = choose_next_task(tasks)

print("===== STUDYMATE'S DECISION =====")

if recommendation:
    print("You should study:")
    print(recommendation["subject"], "-", recommendation["topic"])

    reason = explain_decision(recommendation)

    print("Why this task?")
    print(reason)