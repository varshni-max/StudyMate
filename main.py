
from Storage.database import load_tasks, save_tasks
from agent.agent_loop import run_agent
from agent.study_planner import create_study_plan
from agent.priority_engine import calculate_priority, rank_tasks
from agent.agent_brain import choose_next_task, explain_decision
from agent.task_manager import (
    mark_completed,
    get_pending_tasks,
    get_completed_tasks
)
from agent.agent_brain import analyse_tasks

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

result = analyse_tasks(tasks)

for task in result:
    print(task["subject"], "-", task["topic"])
tasks = load_tasks()

while True:
    print("1. Add a study task")
    print("2. View all tasks")
    print("3. Mark a task completed")
    print("4. View tasks by priority")
    print("5. Create a study plan")
    print("6. Exit")
    print("7. Ask StudyMate for a recommendation")
    print("8. Start Agent Mode")

    choice = input("Choose an option: ")

    if choice == "1":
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

    elif choice == "2":
        if not tasks:
            print("No tasks found!")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "Completed" if task.get("completed", False) else "Pending"
                print(f"\n{i}. {task['subject']} - {task['topic']}")
                print("Status:", status)

    elif choice == "3":
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['subject']} - {task['topic']}")

        if tasks:
            number = int(input("Enter task number to complete: "))
            mark_completed(tasks, number)
            save_tasks(tasks)

    elif choice == "4":
        ranked_tasks = rank_tasks(get_pending_tasks(tasks))

        print("\n===== PRIORITY RANKING =====")

        for task in ranked_tasks:
            score = calculate_priority(task)
            print(f"{task['subject']} - {task['topic']} | Priority: {score}")

    elif choice == "5":
        pending_tasks = get_pending_tasks(tasks)

        if not pending_tasks:
            print("No pending tasks!")
        else:
            daily_hours = float(input("How many hours can you study today? "))

            plan = create_study_plan(pending_tasks, daily_hours)

            print("\n===== YOUR STUDY PLAN =====")

            for task in plan:
                print(
                    task["subject"],
                    "-",
                    task["topic"],
                    ":",
                    task["hours"],
                    "hours"
                )

    elif choice == "6":
        print("Goodbye!")
        break
    elif choice == "7":
        recommendation = choose_next_task(tasks)

        if recommendation:
            print("\n===== STUDYMATE'S RECOMMENDATION =====")

            print("You should study:")
            print(recommendation["subject"], "-", recommendation["topic"])

            reason = explain_decision(recommendation)

            print("\nWhy this task?")
            print(reason)

        else:
            print("All tasks completed!")
    elif choice == "8":
        run_agent(tasks)
    else:
        print("Goodbye!!")
        break