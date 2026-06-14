# app/config.py
# -------------------------------------------------------------------
# PURPOSE: Loads configuration (Ollama URL, model names, secrets) from
# the .env file in one place, so the rest of the app never reads
# environment variables directly.
# WHY: Centralizing config makes the app easy to reconfigure and keeps
# secrets out of the source code.
# USED BY: app/llm.py (and future modules that need settings)
# -------------------------------------------------------------------

import os

from dotenv import load_dotenv

# Load variables from the local .env file into the process environment.
load_dotenv()

# Base URL of the local Ollama server.
OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Name of the local chat model (pulled via `ollama pull <name>`).
OLLAMA_CHAT_MODEL: str = os.getenv("OLLAMA_CHAT_MODEL", "llama3.1")

# Name of the local embedding model (used starting in Phase 1).
OLLAMA_EMBED_MODEL: str = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

# Optional: ElevenLabs key, added in Phase 6. Empty string until then.
ELEVENLABS_API_KEY: str = os.getenv("ELEVENLABS_API_KEY", "")
