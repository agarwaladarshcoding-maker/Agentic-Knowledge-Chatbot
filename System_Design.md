# System Design — Agentic Knowledge Assistant

> Single source of truth for **what we're building**, the **system design**, and **how tasks are carried out**.
> Keep this file in the repo root and update it as the architecture evolves.

---

## 1. What we're building

A single **agentic chatbot** you talk to by **voice or text** that lets you:

- Upload **any file** and get grounded, **cited** answers.
- Connect **Gmail** to surface "what could I have done on the work side" (owed replies, stalled threads, commitments, deadlines).
- Query **SQL / NoSQL databases** in plain English (text-to-SQL, read-only by default).

It uses an **industry-standard RAG stack**: hybrid **BM25 + vector** search, chunking, reranking, and anti-hallucination (grounding, abstention, faithfulness checks).

**Guiding principle:** local-first and incremental. Every phase produces a working, committable milestone. Build the skeleton first, keep it running, add one capability at a time.

---

## 2. Tech stack (locked in)

| Layer | Choice |
|---|---|
| Backend | **Python + FastAPI** |
| Frontend | **React + TypeScript + Tailwind CSS** |
| LLM | **Local model via Ollama** (private, no per-token cost) |
| Embeddings | **Ollama `nomic-embed-text`** (local) |
| Vector store | **Chroma** (local, on-disk) to start; pgvector later if needed |
| Voice | **ElevenLabs** (STT/TTS; key added at the voice phase) |
| Version control | **GitHub** |

**To decide later (not blocking):** final vector store, first SQL + NoSQL databases (suggest Postgres + MongoDB).

---

## 3. Architecture

```mermaid
flowchart TB
    subgraph FE["Frontend - React + TypeScript + Tailwind"]
        UI["Chat UI + file drop + mic button"]
    end
    subgraph BE["Backend - Python + FastAPI"]
        API["REST API"]
        AGENT["Agent (tool-calling + grounding)"]
        ING["Ingestion: parse -> chunk -> embed"]
        RET["Hybrid retrieval: BM25 + vector + RRF + rerank"]
        T2SQL["Text-to-SQL / DB adapters"]
    end
    subgraph LOCAL["Local services"]
        OLLAMA["Ollama (local LLM + embeddings)"]
        VDB["Vector store (Chroma)"]
    end
    subgraph EXT["External sources"]
        FILES["Uploaded files"]
        GMAIL["Gmail (OAuth)"]
        SQLDB["SQL / NoSQL databases"]
        EL["ElevenLabs voice (STT/TTS)"]
    end
    UI --> API --> AGENT
    AGENT --> RET --> VDB
    AGENT --> T2SQL --> SQLDB
    ING --> VDB
    FILES --> ING
    GMAIL --> ING
    AGENT --> OLLAMA
    ING --> OLLAMA
    UI <-->|voice| EL
    EL --- AGENT
```

Three planes: **frontend** (chat + file drop + mic), **backend** (API, agent, ingestion, retrieval, DB adapters), and **local services** (Ollama + Chroma). External sources plug in through adapters so each can be added independently, one phase at a time.

---

## 4. Component responsibilities

| Component | Responsibility | Built in |
|---|---|---|
| Frontend (React/TS/Tailwind) | Chat UI, file upload, mic button, render answers + citations | Phase 0, 6, 7 |
| API layer (FastAPI) | HTTP endpoints, request validation, wiring UI to the brain | Phase 0 |
| Ingestion | Parse files/emails -> chunk -> embed -> store with metadata | Phase 1, 4 |
| Retrieval | Hybrid BM25 + vector search, RRF merge, rerank, abstention | Phase 1, 2 |
| Agent | Decide which tool to call, multi-step reasoning, grounding | Phase 3 |
| DB adapters / text-to-SQL | Translate questions -> safe read-only queries for SQL/NoSQL | Phase 5 |
| Voice (ElevenLabs) | Speech-to-text in, text-to-speech out, barge-in | Phase 6 |
| Local services (Ollama + Chroma) | Private LLM + embeddings, on-disk vector store | Phase 0, 1 |

---

## 5. Repository structure

```text
agentic-knowledge-assistant/
├── backend/
│   ├── app/              # FastAPI app + endpoints (main, chat, upload, ask)
│   ├── ingestion/        # parser.py, chunker.py, embedder.py
│   ├── retrieval/        # search.py, keyword.py, hybrid.py, rerank.py
│   ├── store/            # vector_store.py (Chroma)
│   ├── agent/            # agent loop + tool definitions
│   ├── adapters/         # gmail.py, sql.py, mongo.py
│   ├── requirements.txt
│   └── .env              # secrets (gitignored)
├── frontend/             # React + TypeScript + Tailwind
├── .gitignore
├── .cursorrules          # code-quality rules for the AI
├── PROGRESS.md           # running build diary
├── System_Design.md      # this file
└── README.md
```

---

## 6. Core data flows

**1) Ingestion flow (file or email arrives):**
```text
file/email -> parse to text -> chunk (~700 chars, ~100 overlap)
           -> embed each chunk via Ollama (nomic-embed-text)
           -> store vector + metadata in Chroma
```

**2) Query / answer flow (you ask something):**
```text
question -> agent decides tool -> hybrid retrieve (BM25 + vector -> RRF -> rerank)
         -> build grounded prompt with top chunks
         -> local LLM (Ollama) answers ONLY from context
         -> faithfulness check + attach citations -> reply (text or voice)
```

---

## 7. Core data model (normalized chunk)

Everything searchable — files, emails, later DB rows — is normalized into one shape so retrieval works the same across every source:

```json
{
  "source": "file | gmail | database",
  "doc_id": "unique id of the document/email",
  "chunk_id": "unique id of this chunk",
  "text": "the chunk text",
  "metadata": { "filename": "...", "sender": "...", "date": "..." },
  "timestamp": "ISO-8601"
}
```

---

## 8. API surface (v1)

| Endpoint | What it does | Phase |
|---|---|---|
| `POST /chat` | Plain chat with the local LLM (smoke test) | 0 |
| `POST /upload` | Upload a file -> parse -> chunk -> embed -> store | 1 |
| `POST /ask` | Ask a question -> hybrid retrieve -> grounded, cited answer | 1 |
| `POST /agent` | Agent endpoint: picks tool (docs / gmail / database) | 3 |
| `POST /voice` | Audio in -> STT -> agent -> TTS -> audio out | 6 |

---

## 9. Retrieval pipeline (how hybrid search works)

Two searches run in parallel and are fused, because they fail in opposite ways — vector search understands *meaning* but misses exact terms; BM25 nails *keywords/IDs* but misses paraphrases.

> **Reciprocal Rank Fusion (RRF):** each result's score is `Σ 1 / (k + rank)` with `k = 60`. Items ranked high by *either* search bubble to the top. A reranker (Phase 2) then reorders the merged list by true relevance before the LLM sees it.

---

## 10. Build phases

| Phase | Goal | Definition of Done |
|---|---|---|
| **0. Foundations** | Repo + local LLM skeleton | Send a message, get a reply from the *local* model; first commit pushed |
| **1. Core RAG** | Upload -> cited answers | Upload a PDF, ask, get a correct *cited* answer using hybrid search |
| **2. Trustworthiness** | Anti-hallucination | Reranker + abstention + faithfulness check; eval set measured |
| **3. Agent layer** | Tool-calling | Agent picks the right tool per question |
| **4. Gmail** | Inbox as action engine | OAuth + ingest emails + "what could I have done" + draft replies |
| **5. Databases** | Text-to-SQL | Postgres adapter + safe text-to-SQL + MongoDB adapter |
| **6. Voice** | ElevenLabs round-trip | Hold a spoken conversation with the assistant |
| **7. Polish & deploy** | Recruiter-ready | Live demo link + portfolio-ready GitHub repo |

---

## 11. How tasks are carried out

**The golden loop (repeat for every task):**
1. Give the AI the task prompt.
2. Read its file-by-file explanation.
3. Run & test it yourself.
4. If broken, paste the full error back.
5. Once it works, `git commit`.

Never batch multiple tasks into one prompt. Small steps, always-working code.

**Documentation rules** live in `.cursorrules`. **Reusable task prompt** and per-phase task breakdowns live in the Build Guide. Update `PROGRESS.md` at the end of every session so the project documents itself.
