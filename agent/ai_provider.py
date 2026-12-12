
import json
import urllib.request
import urllib.error
import streamlit as st


def generate_reply(messages):

    try:
        api_key = st.secrets["AI_API_KEY"]
        endpoint = st.secrets["AI_CHAT_COMPLETIONS_URL"]
        model = st.secrets["AI_MODEL"]

    except (KeyError, FileNotFoundError):
        return "AI service is not configured yet."

    payload = {
        "model": model,
        "messages": messages,
        "stream": False
    }

    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}",
    "User-Agent": "StudyMate/1.0"
},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as error:
        try:
            error_data = json.loads(error.read().decode("utf-8"))
            message = error_data.get("error", {}).get(
                "message", "No additional details."
            )
        except Exception:
            message = "Could not read error details."

        return f"HTTP {error.code}: {message}"

    except (urllib.error.URLError, TimeoutError):
        return "Could not connect to the AI service."

    except (KeyError, IndexError, json.JSONDecodeError):
        return "The AI service returned an unexpected response."

