
tasks = []

while True:
    print("\n===== STUDYMATE =====")
    print("1. Add a study task")
    print("2. View all tasks")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        subject = input("Subject: ")
        topic = input("Topic: ")
        difficulty = int(input("Difficulty (1-5): "))
        days_left=int(input("Days until exam:"))

        task = {
            "subject": subject,
            "topic": topic,
            "difficulty": difficulty,
            "days_left": days_left
        }

        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        for task in tasks:
            print("\nSubject:", task["subject"])
            print("Topic:", task["topic"])
            print("Difficulty:", task["difficulty"])
            print("Days until exam:", task["days_left"])

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")
