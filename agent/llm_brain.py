 
import json
import urllib.request
import urllib.error
from pathlib import Path



def ask_llama(prompt):

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    encoded_data = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=encoded_data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["response"]

    except urllib.error.HTTPError as error:
        return f"Ollama returned an HTTP error: {error.code}"

    except urllib.error.URLError:
        return "StudyMate cannot connect to Ollama. Check whether it is running."

    except TimeoutError:
        return "Ollama took too long to respond. Please try again."

    except (json.JSONDecodeError, KeyError):
        return "StudyMate received an unexpected response from Ollama."


def explain_study_task(task, reason):

    prompt = f"""
    You are StudyMate, a helpful study assistant.

    The student needs to study:
    Subject: {task['subject']}
    Topic: {task['topic']}
    Difficulty: {task['difficulty']}/5
    Days left: {task['days_left']}

    Reason for recommendation: {reason}

    Explain why the student should study this topic now.
    Give one practical suggestion to get started.
    Keep your answer encouraging and concise.
    """

    return ask_llama(prompt)

# Temporary conversation memory
conversation_history = []


def chat_with_llama(user_message):

    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    data = {
        "model": "llama3.2:3b",
        "messages": conversation_history,
        "stream": False
    }

    encoded_data = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=encoded_data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["message"]["content"]

        conversation_history.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except (urllib.error.URLError, urllib.error.HTTPError):
        conversation_history.pop()
        return "Could not connect to Ollama."

import json
import urllib.request
import urllib.error


# 1. Connect Python to Ollama
def ask_llama(prompt):

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    encoded_data = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=encoded_data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["response"]

    except urllib.error.HTTPError as error:
        return f"Ollama HTTP error: {error.code}"

    except urllib.error.URLError:
        return "Cannot connect to Ollama."

    except TimeoutError:
        return "Ollama response timed out."

    except (json.JSONDecodeError, KeyError):
        return "Unexpected response from Ollama."


# 2. Explain a recommended study task
def explain_study_task(task, reason):

    prompt = f"""
    You are StudyMate, a helpful study assistant.

    Subject: {task['subject']}
    Topic: {task['topic']}
    Difficulty: {task['difficulty']}/5
    Days left: {task['days_left']}

    Reason: {reason}

    Explain why this topic should be studied now.
    Give one practical suggestion.
    Keep your answer concise.
    """

    return ask_llama(prompt)


# 3. Temporary conversation memory
MEMORY_FILE = Path(__file__).resolve().parent.parent / "conversation_history.json"


def load_memory():

    if MEMORY_FILE.exists():

        with open(MEMORY_FILE, "r") as file:
            return json.load(file)

    return []


def save_memory():

    with open(MEMORY_FILE, "w") as file:
        json.dump(conversation_history, file, indent=4)


conversation_history = load_memory()


# 4. Chat with memory
def chat_with_llama(user_message):

    save_memory()

    data = {
        "model": "llama3.2:3b",
        "messages": conversation_history,
        "stream": False
    }

    encoded_data = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=encoded_data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["message"]["content"]

        conversation_history.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except (urllib.error.URLError, urllib.error.HTTPError):
        conversation_history.pop()
        return "Could not connect to Ollama."

    except (json.JSONDecodeError, KeyError):
        conversation_history.pop()
        return "Unexpected response from Ollama."

    except TimeoutError:
        conversation_history.pop()
        return "Ollama response timed out."
def clear_memory():

    conversation_history.clear()

    save_memory()

    print("StudyMate memory cleared!")
def view_memory():

    if not conversation_history:
        print("No conversation history found.")
        return

    print("\n===== STUDYMATE MEMORY =====")

    for message in conversation_history:
        print(message["role"], ":", message["content"])