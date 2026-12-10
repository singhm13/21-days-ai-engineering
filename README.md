# 21 Days of AI Engineer Interview Prep

A practical, beginner-friendly challenge focused on building LLM applications. No traditional machine learning or deep learning required. Each day includes a 15-minute lesson and 45 minutes of independent practice. Beginners are welcome; technical interview readiness still requires programming practice.

## Start here: Day 0

[Day 0 setup guide and video outline](https://docs.google.com/document/d/1L-jETA5a0FPx8O8WgaMAhJFy2TqfCL-Xi21QEWgEEGI/edit)

1. Create a free GitHub account and install [Git](https://git-scm.com/downloads), [Cursor](https://cursor.com/download), and [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Open Cursor. Press Ctrl+Shift+P (Windows/Linux) or Cmd+Shift+P (Mac). Type Git: Clone, select it, paste `https://github.com/singhm13/21-days-ai-engineering.git`, and press Enter. Select Documents as the parent folder, then click Open when asked. No fork, GitHub login in Cursor, or commit is required for the course.
3. Open Terminal > New Terminal and run:

```bash
uv python install 3.12
uv sync --python 3.12
uv run python day-00-setup/setup_check.py --offline
```

4. Create a free [Groq API key](https://console.groq.com/keys). Copy .env.example to .env in the project root, fill in GROQ_API_KEY, save, and close the file. Check [supported models](https://console.groq.com/docs/models) if the default model is unavailable.

```bash
uv run python day-00-setup/setup_check.py
uv run python day-00-setup/hello_llm.py
```

5. Complete the [Day 0 challenge](day-00-setup/challenge.md). The guide provides exact text to copy, where to paste it, and what to expect. Use --offline when the provider is unavailable; the program prints the request but returns a fixed fixture, not a real model response.

## Roadmap

| Day | Topic |
| --- | --- |
| 0 | Environment setup and AI-assisted coding |
| 1 | [LLM fundamentals](day-01-llm-fundamentals/README.md) |
| 2 | [RAG fundamentals](day-02-rag-fundamentals/README.md) |
| 3 | [Retrieval strategies](day-03-retrieval-strategies/README.md) |
| 4 | [Advanced RAG](day-04-advanced-rag/README.md) |
| 5 | Agent fundamentals |
| 6 | Tool calling |
| 7 | Agentic design patterns |
| 8 | Agent orchestration |
| 9 | Multi-agent systems |
| 10 | Agent reliability |
| 11 | Model Context Protocol (MCP) |
| 12 | Memory |
| 13 | LLM evaluations |
| 14 | RAG evaluations |
| 15 | Agent evaluations |
| 16 | Security |
| 17 | Optimization |
| 18 | Production readiness |
| 19 | RAG system design |
| 20 | Agentic system design |
| 21 | Multi-agent system design |

Days 0 through 4 are available. Future exercises will be added as the series progresses. Before a new lesson, save your files, open the course folder in Cursor, and run `git pull --ff-only` in its terminal. If you previously forked, click Sync fork on GitHub first. If Git reports a conflict or local changes would be overwritten, do not discard your work; clone the public repository into a new parent folder and set up .env again using Day 0.

## Daily routine

15 minutes watching, 5 minutes active recall, 25 minutes solving the challenge, 10 minutes answering interview questions aloud, and 5 minutes checking your work. Day 0 uses the 45-minute practice block for setup and a shorter challenge. Allow extra time if necessary.

Use AI as a tutor rather than a substitute for learning. See [AGENTS.md](AGENTS.md).

## Troubleshooting and safety

- uv not found: reopen your terminal after installing.
- File not found: open the repository root.
- HTTP 401: check your API key privately. HTTP 400/404: check the model ID. HTTP 429: wait for the free-tier quota to reset or use offline mode.
- Cursor quota exhausted: use any editor and a free AI chat with non-secret code snippets.
- Never commit .env, .venv, caches, API keys or sensitive data. Revoke exposed keys immediately.
- Day 0 has no third-party Python dependencies. If uv is unavailable, Python 3.11+ can run the scripts directly.

Official resources: [Cursor pricing](https://cursor.com/pricing), [Groq rate limits](https://console.groq.com/docs/rate-limits), [Groq quickstart](https://console.groq.com/docs/quickstart).

The course targets free tools and free API quotas. No paid upgrade is required for the starter exercises.
