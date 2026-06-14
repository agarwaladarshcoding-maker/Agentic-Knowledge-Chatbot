# app/main.py
# -------------------------------------------------------------------
# PURPOSE: The FastAPI application. Defines the HTTP endpoints and wires
# incoming requests to the right logic. For Phase 0 it exposes a single
# POST /chat endpoint that returns a reply from the local LLM.
# WHY: This is the entry point the frontend talks to.
# USED BY: uvicorn (run with `uvicorn app.main:app --reload`)
# -------------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.llm import chat

# Create the FastAPI app with a friendly title shown in the auto docs (/docs).
app = FastAPI(title="Agentic Knowledge Assistant API", version="0.1.0")

# Allow the local frontend (Vite dev server) to call this API during development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    """Shape of the JSON body for POST /chat."""

    message: str  # the user's message


class ChatResponse(BaseModel):
    """Shape of the JSON response for POST /chat."""

    reply: str  # the model's reply


@app.get("/health")
def health() -> dict:
    """Simple health check so you can confirm the server is running."""
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest) -> ChatResponse:
    """Take a user message, ask the local LLM, and return the reply.

    Args:
        request: JSON body containing the user's `message`.

    Returns:
        A ChatResponse with the model's `reply`.
    """
    try:
        reply = chat(request.message)
    except Exception as error:  # e.g. Ollama not running
        # Return a clear 502 so the frontend can show a helpful message.
        raise HTTPException(
            status_code=502,
            detail=f"Could not reach the local LLM. Is Ollama running? ({error})",
        )
    return ChatResponse(reply=reply)
