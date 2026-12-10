# Day 4: advanced rag

[Complete viewer guide, exact steps, interview questions and answers](https://docs.google.com/document/d/1x1cpxYk1jsz3ok8fY-r00yfGQJeAEZqv7vGsIR_1Qn4/edit)

## Setup
Open the course folder in Cursor. Save open files. Use Terminal > New Terminal. If the rag_lab folder is missing, run git pull --ff-only. Do not discard changes if Git reports a conflict. Clone a fresh copy as described in Day 0 if needed.

The first Qdrant/FastEmbed command installs local dependencies and downloads a small embedding model. Internet and disk space are required on first use. No Qdrant account, Docker, or paid API is needed. The database is in memory and rebuilt each run. Groq is optional for live generation; retrieval works without a Groq key. If the first download fails, retry on a stable connection. If unavailable, use the example outputs in the viewer guide and run the dependency-free tests.

## Guided challenge
1. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 4`. A single top-1 result cannot cover two independent policy documents. Look for refund-current and shipping in the merged unique sources. If the coverage check fails, inspect the rankings; the model can rank differently.
2. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 4 --missing`. Expected: Missing required evidence: shipping (possibly additional IDs) and Answer: I do not have enough evidence to answer both parts.
3. Run the first command again with --live if Groq is available. Expected: 30-day return window and 3 to 5 business days for standard delivery, with source IDs. The subqueries are supplied manually for this example, and the coverage check uses known expected IDs; a general production system needs a relevance/coverage method and evaluation.

## Check your work
Run `uv run python rag_lab/test_lab.py`. Expected: Ran 5 tests and OK. Tests check pure Python logic, not live Qdrant, model ranking, or Groq. Save observations in notes.md. If stuck, ask your AI tutor for the exact file, edit, command and expected output, without sharing secrets.
