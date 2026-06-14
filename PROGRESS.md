# Progress Diary

> Update this at the end of every work session: what you built, which files
> changed, and what's next. Future-you (and your résumé) will thank you.

---

## Phase 0 — Foundations (skeleton)

**Status:** scaffold generated ✅ (in progress until first commit is pushed)

**What exists now:**
- `System_Design.md` — full architecture, data model, API surface, phase plan.
- `.cursorrules` — documentation rules the AI must follow.
- `backend/` — FastAPI app with a documented `POST /chat` endpoint wired to
  the local Ollama model (`app/main.py`, `app/llm.py`, `app/config.py`).
- `frontend/` — minimal React + TS + Tailwind chat UI that calls `/chat`.
- Placeholder folders for later phases (`ingestion/`, `retrieval/`, `store/`,
  `agent/`, `adapters/`), each with a README describing its future role.

**Next steps:**
1. Install Ollama; `ollama pull llama3.1` and `ollama pull nomic-embed-text`.
2. Run backend + frontend (see README), confirm a reply from the local model.
3. `git init`, commit, and push to GitHub.
4. Begin **Phase 1, Task 1.1** — file upload + text extraction.

---

## Template for future entries

### <date> — Phase X, Task X.Y
- **Goal:**
- **Files changed:**
- **What works now:**
- **Verified by:**
- **Next:**
