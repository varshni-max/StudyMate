def calculate_priority(difficulty,days_left):
    urgency=6-min(days_left,5)
    priority=(difficulty*2)+urgency
    return priority
print("======STUDYMATE======")
subject=input("Enter your Subject:")
topic=input("Enter your difficult Topic:")
difficulty=int(input("Difficulty(1-5):"))
days_left=int(input("Days until exam:"))
priority=calculate_priority(difficulty,days_left)
print("\n======STUDY ANALYSIS========")
print("Subject:",subject)
print("Topic:",topic)
print("Priority score:",priority)
if priority>=12:
    print("Recommendation: High priority. Study this first")
elif priority>=8:
    print("Recommendation: Medium priority. Schedule it soon")
else:
    print("Recommendation: lower priority. Revise regularly")
    