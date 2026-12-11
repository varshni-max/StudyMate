from agent.study_planner import create_study_plan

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
        "difficulty": 2,
        "days_left": 7
    }
]

plan = create_study_plan(tasks, 4)

print("===== YOUR STUDY PLAN =====")

for task in plan:
    print(
        task["subject"],
        "-",
        task["topic"],
        ":",
        task["hours"],
        "hours"
    )