# ingestion/

**Built in Phase 1 & 4.** Turns raw sources into searchable chunks.

Planned files:
- `parser.py` — extract plain text from PDF/docx/txt (OCR later).
- `chunker.py` — split text into overlapping chunks (~700 chars, ~100 overlap).
- `embedder.py` — embed each chunk via Ollama `nomic-embed-text`.

See `System_Design.md` §6 (data flows) and §7 (chunk model).
