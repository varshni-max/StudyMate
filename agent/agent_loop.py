from agent.agent_brain import choose_next_task, explain_decision
from Storage.database import save_tasks


def run_agent(tasks):

    print("\n===== STUDYMATE AGENT ACTIVATED =====")

    while True:

        # 1. OBSERVE + ANALYSE
        recommendation = choose_next_task(tasks)

        # 2. EVALUATE
        if recommendation is None:
            print("All study tasks completed!")
            break

        # 3. DECIDE
        print("\nYour next task:")
        print(recommendation["subject"], "-", recommendation["topic"])

        print("Reason:", explain_decision(recommendation))

        # 4. ACT
        response = input("\nDid you complete this task? (y/n/q): ").lower()

        # 5. EVALUATE RESULT
        if response == "y":
            recommendation["completed"] = True
            save_tasks(tasks)
            print("Progress saved! Moving to the next task.")

        elif response == "n":
            print("Task remains pending. Ending this session.")
            break

        elif response == "q":
            print("Agent session ended.")
            break

        else:
            print("Invalid choice. Try again.")