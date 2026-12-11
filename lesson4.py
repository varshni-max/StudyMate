
from datetime import date, timedelta

tasks = []

def add_task():
    subject = input("Subject: ")
    topic = input("Topic: ")
    difficulty = int(input("Difficulty (1-5): "))
    days_left = int(input("Days until exam: "))

    task = {
        "subject": subject,
        "topic": topic,
        "difficulty": difficulty,
        "days_left": days_left
    }

    tasks.append(task)
    print("Task added!")


def create_schedule():

    if not tasks:
        print("Please add tasks first.")
        return

    daily_hours = float(input("Available study hours per day: "))

    if daily_hours <= 0:
        print("Study hours must be positive.")
        return

    today = date.today()

    ranked_tasks = sorted(
        tasks,
        key=lambda task: task["difficulty"] * 2 +
        (6 - min(task["days_left"], 5)),
        reverse=True
    )

    print("\n===== YOUR STUDY PLAN =====")

    for i, task in enumerate(ranked_tasks):

        study_date = today + timedelta(
            days=i % max(1, min(task["days_left"], 5))
        )

        print("\nDate:", study_date)
        print("Subject:", task["subject"])
        print("Topic:", task["topic"])
        print("Suggested study time:", daily_hours, "hours")


while True:

    print("\n===== STUDYMATE =====")
    print("1. Add task")
    print("2. Generate study plan")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        create_schedule()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
