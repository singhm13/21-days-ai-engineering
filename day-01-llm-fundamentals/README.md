# Day 1: LLM fundamentals

[Video outline and study guide](https://docs.google.com/document/d/1Z066hBGZumlISEEGpqdz6pP4Nr4o-wqIJiaPOndGSls/edit)

## Interview problem

A support team needs an LLM to route incoming tickets to billing, technical, or other. The output must be JSON that software can read, not an essay. How would you choose the model, messages, sampling settings and token budget?

## 45-minute practice

5 minutes: explain tokens, context and prompt roles without notes.

25 minutes: run the baseline, modify the candidate configuration, run it and compare.

10 minutes: answer the interview questions aloud.

5 minutes: run the tests and complete your evidence log.

## Run from the repository root

```bash
uv run python day-01-llm-fundamentals/lab.py --case baseline --offline
uv run python day-01-llm-fundamentals/lab.py --case baseline
```

Open `lab.py`. The baseline is deliberately vague. Edit only CANDIDATE_SYSTEM, CANDIDATE_TEMPERATURE, CANDIDATE_TOP_P, CANDIDATE_MAX_TOKENS and CANDIDATE_JSON_MODE. Keep top_p unchanged if you change temperature. Start with the configured model (from .env) and only compare a second model if you have quota.

```bash
uv run python day-01-llm-fundamentals/lab.py --case candidate --offline
uv run python day-01-llm-fundamentals/lab.py --case candidate
uv run python day-01-llm-fundamentals/lab.py --case candidate --ticket technical
uv run python day-01-llm-fundamentals/test_lab.py
```

Offline mode is a synthetic fixture, not a live experiment. It has no real token counts or latency. The displayed request contains no API key. If a live call is truncated or empty, raise the completion cap and try once more. If quota is exhausted, do the offline work and record live results as pending.

## Requirements

- One JSON object, exactly two fields: category (billing, technical, or other) and reason (nonempty string, preferably short).
- A duplicate charge should route to billing; a login page error should route to technical.
- Use a clear system instruction and separate user ticket.
- Enable JSON object mode if the model supports it, explicitly ask for JSON and validate the schema in code.
- Pick a bounded completion budget. Reasoning tokens may consume part of that budget. Do not set an arbitrarily tiny cap.
- Record actual provider-reported usage when available. Do not claim a quality or cost improvement based only on the offline fixture or two calls.

## Evidence log

Copy `notes.md` or fill it in locally. Compare the actual output, schema validity, category correctness, prompt/completion/total tokens, and elapsed time. Explain why the baseline and candidate differ. If the candidate changes several things, it is not a controlled experiment.

## Interview questions

1. What is a token? How does a context window differ from the output limit?
2. How do system, user, assistant and tool messages differ?
3. How would you choose between a small and a large model?
4. What do temperature and top_p control? Does temperature zero guarantee correct or identical answers?
5. Does valid JSON guarantee the right schema or a correct business decision?

Try first, then check [reference notes](solution.md).

## Official references

- [Groq text generation](https://console.groq.com/docs/text-chat)
- [Groq model catalog](https://console.groq.com/docs/models)
- [Groq structured outputs](https://console.groq.com/docs/structured-outputs)
- [Groq reasoning](https://console.groq.com/docs/reasoning)
