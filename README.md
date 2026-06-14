# Agentic Knowledge Assistant

A local-first agentic chatbot (voice + text) that answers questions over your files,
Gmail, and databases using an industry-standard RAG stack (hybrid BM25 + vector
search, chunking, reranking, anti-hallucination).

> **Design doc:** see [`System_Design.md`](./System_Design.md) for the full architecture,
> data model, API surface, and phase plan. **Build diary:** [`PROGRESS.md`](./PROGRESS.md).

## Tech stack

- **Backend:** Python + FastAPI
- **Frontend:** React + TypeScript + Tailwind CSS
- **LLM + embeddings:** local via **Ollama**
- **Vector store:** Chroma (local)
- **Voice:** ElevenLabs (added in Phase 6)

---

## Phase 0 — quickstart

This repo currently contains the **Phase 0 skeleton**: a FastAPI backend with a
`POST /chat` endpoint wired to your **local Ollama** model, plus a minimal React UI.

### 1. Prerequisites

- Python 3.11+
- Node.js 18+
- [Ollama](https://ollama.com) installed and running

```bash
# pull the local models used by the project
ollama pull llama3.1
ollama pull nomic-embed-text
```

### 2. Run the backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then edit if needed
uvicorn app.main:app --reload --port 8000
```

Test it:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, who are you?"}'
```

### 3. Run the frontend

```bash
cd frontend
npm install
npm run dev
```

Open the printed URL, type a message, and you should get a reply from your local model.

### 4. First commit

```bash
git init
git add .
git commit -m "Phase 0: project skeleton + local /chat endpoint"
# create an empty repo on GitHub, then:
git remote add origin <your-repo-url>
git push -u origin main
```

**Phase 0 Definition of Done:** you type a message in the UI and get a reply from
your *local* model, and the first commit is pushed. ✅

---

## Project layout

See [`System_Design.md`](./System_Design.md#5-repository-structure). Folders for later
phases (`ingestion/`, `retrieval/`, `store/`, `agent/`, `adapters/`) contain README
placeholders describing what they will hold.
