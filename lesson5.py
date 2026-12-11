
import json
import os

FILE_NAME = "study_data.json"


def load_tasks():

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME, "r") as file:
            return json.load(file)

    return []


def save_tasks(tasks):

    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):

    subject = input("Subject: ")
    topic = input("Topic: ")
    difficulty = int(input("Difficulty (1-5): "))
    days_left = int(input("Days until exam: "))

    task = {
        "subject": subject,
        "topic": topic,
        "difficulty": difficulty,
        "days_left": days_left,
        "completed": False
    }

    tasks.append(task)

    save_tasks(tasks)

    print("Task saved successfully!")


def view_tasks(tasks):

    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks):

        print("\nTask number:", i + 1)
        print("Subject:", task["subject"])
        print("Topic:", task["topic"])
        print("Difficulty:", task["difficulty"])
        print("Days left:", task["days_left"])
        print("Completed:", task["completed"])


def main():

    tasks = load_tasks()

    while True:

        print("\n===== STUDYMATE =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            print("Your study data is saved!")
            break

        else:
            print("Invalid option!")


main()
