
tasks = []

def calculate_priority(difficulty, days_left):
    urgency = 6 - min(days_left, 5)
    priority = (difficulty * 2) + urgency
    return priority


def add_task():
    subject = input("Enter subject: ")
    topic = input("Enter topic: ")
    difficulty = int(input("Difficulty (1-5): "))
    days_left = int(input("Days until exam: "))

    priority = calculate_priority(difficulty, days_left)

    task = {
        "subject": subject,
        "topic": topic,
        "difficulty": difficulty,
        "days_left": days_left,
        "priority": priority
    }

    tasks.append(task)

    print("Task added successfully!")


def view_tasks():

    if not tasks:
        print("No tasks available.")
        return

    ranked_tasks = sorted(
        tasks,
        key=lambda task: task["priority"],
        reverse=True
    )

    print("\n===== PRIORITY RANKING =====")

    for task in ranked_tasks:
        print("\nSubject:", task["subject"])
        print("Topic:", task["topic"])
        print("Difficulty:", task["difficulty"])
        print("Days left:", task["days_left"])
        print("Priority:", task["priority"])
        

while True:

    print("\n===== STUDYMATE =====")
    print("1. Add study task")
    print("2. View priority ranking")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        print("StudyMate closed.")
        break

    else:
        print("Invalid choice!")
