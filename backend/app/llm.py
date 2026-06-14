# app/llm.py
# -------------------------------------------------------------------
# PURPOSE: Talks to the LOCAL Ollama server to get a chat reply.
# This is the only place that knows how to call the model, so the rest
# of the app can just call `chat(message)` without caring about HTTP.
# WHY: Isolating the LLM call makes it easy to swap models or providers
# later without touching the API layer.
# USED BY: app/main.py (the /chat endpoint)
# -------------------------------------------------------------------

import httpx

from app.config import OLLAMA_BASE_URL, OLLAMA_CHAT_MODEL


def chat(message: str) -> str:
    """Send a single user message to the local Ollama model and return its reply.

    Args:
        message: The user's text message.

    Returns:
        The model's reply as plain text.

    Raises:
        httpx.HTTPError: If the Ollama server cannot be reached or errors.
    """
    # Ollama's chat API expects a list of role/content messages.
    payload = {
        "model": OLLAMA_CHAT_MODEL,
        "messages": [{"role": "user", "content": message}],
        "stream": False,  # get the full reply at once (simpler for Phase 0)
    }

    # POST to the local Ollama server. 120s timeout: local models can be slow.
    response = httpx.post(
        f"{OLLAMA_BASE_URL}/api/chat",
        json=payload,
        timeout=120.0,
    )
    response.raise_for_status()  # turn HTTP errors into exceptions

    data = response.json()
    # The reply text lives at data["message"]["content"] in Ollama's response.
    return data["message"]["content"]
