

import httpx
import streamlit as st


def generate_reply(messages):

    try:
        api_key = st.secrets["AI_API_KEY"]
        endpoint = st.secrets["AI_CHAT_COMPLETIONS_URL"]
        model = st.secrets["AI_MODEL"]

    except (KeyError, FileNotFoundError):
        return "AI service is not configured yet."

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
        "User-Agent": "StudyMate/1.0"
    }

    payload = {
        "model": model,
        "messages": messages,
        "stream": False
    }

    try:
        response = httpx.post(
            endpoint,
            headers=headers,
            json=payload,
            timeout=45
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except httpx.HTTPStatusError as error:
        return (
            f"HTTP {error.response.status_code}: "
            f"{error.response.text[:1000]}"
        )

    except httpx.RequestError as error:
        return f"Connection error: {str(error)[:500]}"

    except (KeyError, IndexError, ValueError):
        return "Unexpected response from AI service."
