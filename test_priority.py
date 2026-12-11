
from agent.priority_engine import rank_tasks

tasks = [
    {
        "subject": "Maths",
        "topic": "Integrals",
        "difficulty": 5,
        "days_left": 2
    },
    {
        "subject": "Physics",
        "topic": "Semiconductors",
        "difficulty": 3,
        "days_left": 7
    },
    {
        "subject": "Chemistry",
        "topic": "Atomic Structure",
        "difficulty": 2,
        "days_left": 1
    }
]

ranked_tasks = rank_tasks(tasks)

print("===== STUDY PRIORITY RANKING =====")

for task in ranked_tasks:
    print(task["subject"], "-", task["topic"])
