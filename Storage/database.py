
import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent.parent / "study_data.json"


def load_tasks():
    if FILE_PATH.exists():
        with open(FILE_PATH, "r") as file:
            return json.load(file)

    return []


def save_tasks(tasks):
    with open(FILE_PATH, "w") as file:
        json.dump(tasks, file, indent=4)
