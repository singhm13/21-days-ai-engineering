# Day 2: rag fundamentals

[Complete viewer guide, exact steps, interview questions and answers](https://docs.google.com/document/d/1uZpNICFWKo044-ueHn17MSK6OOhv5RdnCrE5sQ0Nxz4/edit)

## Setup
Open the course folder in Cursor. Save open files. Use Terminal > New Terminal. If the rag_lab folder is missing, run git pull --ff-only. Do not discard changes if Git reports a conflict. Clone a fresh copy as described in Day 0 if needed.

The first Qdrant/FastEmbed command installs local dependencies and downloads a small embedding model. Internet and disk space are required on first use. No Qdrant account, Docker, or paid API is needed. The database is in memory and rebuilt each run. Groq is optional for live generation; retrieval works without a Groq key. If the first download fails, retry on a stable connection. If unavailable, use the example outputs in the viewer guide and run the dependency-free tests.

## Guided challenge
1. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 2`. Check Indexed 8 chunks in Qdrant; vector size: 384. Look for refund-current (30 days), not the archived 14-day policy. The order can vary.
2. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 2 --question "How long does standard delivery take?"`. Check for shipping (3 to 5 business days).
3. Run `uv run --with "qdrant-client>=1.14,<2" --with "fastembed>=0.6,<1" python rag_lab/lab.py --day 2 --live` if the Day 0 Groq key works. Expected answer: 30 days for unopened items, with [refund-current] or a corresponding citation. Inspect the citation; do not assume it is correct. If Groq is unavailable, the displayed evidence is enough to practice retrieval.

## Check your work
Run `uv run python rag_lab/test_lab.py`. Expected: Ran 5 tests and OK. Tests check pure Python logic, not live Qdrant, model ranking, or Groq. Save observations in notes.md. If stuck, ask your AI tutor for the exact file, edit, command and expected output, without sharing secrets.
