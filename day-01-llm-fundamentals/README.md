# Day 1: LLM fundamentals

[Video outline and exact step-by-step guide](https://docs.google.com/document/d/1Z066hBGZumlISEEGpqdz6pP4Nr4o-wqIJiaPOndGSls/edit)

## The interview problem

Route a customer support ticket to billing, technical or other. Return a JSON object the application can validate. Everyone follows the same exercise. No code from scratch, new packages, model switching or Git commits are required.

## 5 minutes: recall

Say aloud: What is a token? What is a context window? What is a system prompt? Use the Google Doc if stuck, then try again.

## 25 minutes: follow these steps in order

1. Open Cursor, then File > Open Folder. Select your course folder. You should see pyproject.toml and day-00-setup in Explorer. Save any open edits. If day-01-llm-fundamentals is missing, open Terminal > New Terminal and run `git pull --ff-only`. If you previously forked, click Sync fork on GitHub before pulling. If Git reports a conflict, do not delete changes; clone the public repository into a new parent folder and follow Day 0 to configure .env. 
2. Click Terminal > New Terminal. Paste this command and press Enter:

```bash
uv run python day-01-llm-fundamentals/lab.py --case baseline --offline
```

Expected: REQUEST (no secrets), a synthetic paragraph, Schema valid: False, Correct category: False, and no token usage. This is intentional.

3. Run the baseline live if you have a working free Groq key:

```bash
uv run python day-01-llm-fundamentals/lab.py --case baseline
```

Record the result in notes.md. A live model may return valid or invalid JSON; do not assume it fails. If the API is unavailable, write "live pending" and continue offline.

4. In Explorer, expand day-01-llm-fundamentals and click lab.py. Find the five consecutive lines starting CANDIDATE_SYSTEM and ending CANDIDATE_JSON_MODE. Select only those lines, not the comment above or the function below. Paste this exact block:

```python
CANDIDATE_SYSTEM = "Classify the user ticket as billing, technical, or other. Return only a JSON object with exactly two fields: category and reason. Keep the reason short."
CANDIDATE_TEMPERATURE = 0.3
CANDIDATE_TOP_P = 1.0
CANDIDATE_MAX_TOKENS = 512
CANDIDATE_JSON_MODE = True
```

Press Ctrl+S (Windows/Linux) or Cmd+S (Mac). Do not change the model, other code, capitalization or quotes. The system message specifies the job; lower temperature reduces sampling randomness; top_p stays fixed; the cap bounds generation; True requests JSON object mode.

5. Return to the terminal. Run:

```bash
uv run python day-01-llm-fundamentals/lab.py --case candidate --offline
```

Expected: temperature 0.3, top_p 1.0, max_completion_tokens 512 and response_format json_object in REQUEST, then Schema valid: True and Correct category: True. The synthetic response is fixed by the fixture; it is not a model quality test. If the request still shows old values, save lab.py and run again. If syntax error, replace the same five lines again.

6. Run the two live commands if your key works. If not, run both with --offline added at the end.

```bash
uv run python day-01-llm-fundamentals/lab.py --case candidate
uv run python day-01-llm-fundamentals/lab.py --case candidate --ticket technical
```

Expected live categories: billing, then technical. Both should have Schema valid: True and Correct category: True. If a result is empty or finish reason is length, change only CANDIDATE_MAX_TOKENS to 1024, save, retry once. If HTTP 400 says JSON mode is unsupported, set CANDIDATE_JSON_MODE = False, keep the explicit prompt, retry once, and record the limitation. If another API error or quota persists, finish offline and mark live checks pending. Do not pay or share your key.

7. Click notes.md inside the same folder. Fill in the three sections using the exact labels in the terminal. Write N/A for unavailable values and save. Explain why the candidate request is more specific; do not claim two examples prove reliability or that offline numbers show cost or speed.

## 10 minutes: interview practice

Answer each question aloud, then check [the reference answers](solution.md).

1. What is a token and how is a context window different from an output cap?
2. What are system, user, assistant and tool messages?
3. How do you choose a model for this task?
4. What do temperature and top_p control? Does zero temperature guarantee correctness?
5. Does valid JSON guarantee a correct category?

## 5 minutes: final check

```bash
uv run python day-01-llm-fundamentals/test_lab.py
```

Expected: Ran 4 tests and OK. These check local request construction and validation, not live model accuracy. If tests fail, copy the error (no secrets) into the tutor with the file name. Save lab.py and notes.md. No upload or commit is required.

If stuck for two minutes, ask Cursor: "I am on step [number] of Day 1. Here is the error, without secrets: [paste error]. Tell me exactly which file to open, what to change, what to run and what I should see. Give the corrected code if needed."
