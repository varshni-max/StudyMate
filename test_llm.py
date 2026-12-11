from agent.llm_brain import explain_study_task

sample_task = {
    "subject": "Mathematics",
    "topic": "Integration",
    "difficulty": 5,
    "days_left": 2
}

reason = "This topic is difficult and the deadline is approaching."

answer = explain_study_task(sample_task, reason)

print("\nSTUDYMATE'S AI EXPLANATION:")
print(answer)