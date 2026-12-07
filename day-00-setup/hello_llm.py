"""Run from the repository root. Edit SYSTEM_PROMPT and QUESTION for the challenge."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared.llm_client import ask

SYSTEM_PROMPT = "You are a helpful teacher. Explain in simple language."
QUESTION = "What is an API? Answer in two short sentences."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="Use a fixed example, no API call")
    args = parser.parse_args()
    print("System instruction:", SYSTEM_PROMPT)
    print("User question:", QUESTION)
    try:
        answer, tokens = ask(SYSTEM_PROMPT, QUESTION, offline=args.offline)
    except RuntimeError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(answer)
    print(f"Total tokens: {tokens if tokens is not None else 'N/A (not reported or offline)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
