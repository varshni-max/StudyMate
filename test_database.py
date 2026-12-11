
from Storage.database import load_tasks, save_tasks

# Load existing tasks
tasks = load_tasks()

print("Before saving:")
print(tasks)

# Save the same tasks
save_tasks(tasks)

# Load them again
new_tasks = load_tasks()

print("After saving:")
print(new_tasks)
