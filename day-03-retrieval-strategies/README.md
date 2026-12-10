# Day 3: retrieval strategies

[Complete viewer guide, exact steps, interview questions and answers](https://docs.google.com/document/d/1ftOkSfT1MM5AshMDB5OaqhvnOQdDoneEsrpSNbn5g6k/edit)

## Setup
Open the course folder in Cursor. Save open files. Use Terminal > New Terminal. If the rag_lab folder is missing, run git pull --ff-only. Do not discard changes if Git reports a conflict. Clone a fresh copy as described in Day 0 if needed.

The first Qdrant/FastEmbed command installs local dependencies and downloads a small embedding model. Internet and disk space are required on first use. No Qdrant account, Docker, or paid API is needed. The database is in memory and rebuilt each run. Groq is optional for live generation; retrieval works without a Groq key. If the first download fails, retry on a stable connection. If unavailable, use the example outputs in the viewer guide and run the dependency-free tests.

## Guided challenge
1. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 3`. Compare Dense search, BM25 keyword search, Hybrid (RRF) and Current only + rule rerank. Look for error42 at the top of BM25 and final. Dense ordering can vary.
2. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 3 --question "How long do I have to return an unopened item?"`. Look for refund-old in the unfiltered lists if present; confirm the final list excludes archived records.
3. Run the default command again with --top-k 1. Compare how much evidence is passed. The second stage is a simple exact-code heuristic, not a neural reranker; production may use a cross-encoder. BM25 and RRF are computed in Python over this tiny corpus; Qdrant performs dense retrieval and filtering.

## Check your work
Run `uv run python rag_lab/test_lab.py`. Expected: Ran 5 tests and OK. Tests check pure Python logic, not live Qdrant, model ranking, or Groq. Save observations in notes.md. If stuck, ask your AI tutor for the exact file, edit, command and expected output, without sharing secrets.
