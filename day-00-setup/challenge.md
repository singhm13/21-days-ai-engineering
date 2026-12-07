# Day 0: Your first AI interview coach

Use the [Day 0 Google Doc](https://docs.google.com/document/d/1L-jETA5a0FPx8O8WgaMAhJFy2TqfCL-Xi21QEWgEEGI/edit) for setup. Everyone follows the same steps. No Git commit or new code from scratch is required.

1. In Cursor, open the course folder. Click the Explorer icon (two files on the left). Expand day-00-setup and click hello_llm.py.
2. Find the two lines beginning SYSTEM_PROMPT and QUESTION. Replace only those two lines with the following, including the quotes:

```python
SYSTEM_PROMPT = "You are an AI engineering interview coach. Give one beginner interview question, a short expected answer, and a difficulty label."
QUESTION = "Give me one interview question about RAG."
```

3. Save with Ctrl+S (Windows/Linux) or Cmd+S (Mac). Open Terminal > New Terminal and paste this command, then press Enter:

```bash
uv run python day-00-setup/hello_llm.py --offline
```

Check that the terminal prints your new System instruction and User question. The answer is a fixed offline fixture. This checks the edit, not real inference.

4. Run the same command without --offline:

```bash
uv run python day-00-setup/hello_llm.py
```

Expected live result: one RAG question, a short answer, a difficulty label, and total tokens if reported. Wording may vary. If the API is unavailable, continue with offline mode and write "live check pending."

5. Replace only the QUESTION line with:

```python
QUESTION = "Give me one interview question about tool calling."
```

Save and run the offline command again, then the live command if available. The printed question should now mention tool calling. A live answer should match the new topic.

6. If you see a syntax error, check both lines against the exact examples, including opening and closing quotes. If you see the old question, save the file and run again. If you see file not found, reopen the course folder in Cursor. For API errors, follow the Day 0 guide. Do not share your key.

7. Answer aloud: What is an API? What is the difference between Cursor and Groq? Why do we keep the key in .env? Check the answers in the Google Doc. Save your work locally.

Time: 20 minutes setup, 15 minutes practice, 5 minutes explanation, 5 minutes verification. First-time setup can take longer.
