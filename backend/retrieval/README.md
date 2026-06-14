# retrieval/

**Built in Phase 1 & 2.** Finds the most relevant chunks for a question.

Planned files:
- `search.py` — vector (semantic) search.
- `keyword.py` — BM25 keyword search.
- `hybrid.py` — run both and merge with Reciprocal Rank Fusion (k=60).
- `rerank.py` — reorder merged results by true relevance.

See `System_Design.md` §9 (retrieval pipeline).
