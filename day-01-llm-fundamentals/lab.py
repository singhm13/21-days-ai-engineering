"""Day 1: inspect an LLM request and improve a ticket router."""
import argparse
import json
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared.llm_client import config

TICKETS = {
    "billing": "I was charged twice for my subscription this month.",
    "technical": "The login page returns an error whenever I sign in.",
}

# EDIT ONLY THE FIVE LINES BELOW. Copy the exact block from the Day 1 guide.
CANDIDATE_SYSTEM = "Help the customer support team."
CANDIDATE_TEMPERATURE = 1.0
CANDIDATE_TOP_P = 1.0
CANDIDATE_MAX_TOKENS = 1024
CANDIDATE_JSON_MODE = False


def build_payload(case, ticket, model):
    if case == "baseline":
        system, temperature, top_p, cap, json_mode = (
            "Help the customer support team.", 1.0, 1.0, 1024, False
        )
    else:
        system, temperature, top_p, cap, json_mode = (
            CANDIDATE_SYSTEM, CANDIDATE_TEMPERATURE, CANDIDATE_TOP_P,
            CANDIDATE_MAX_TOKENS, CANDIDATE_JSON_MODE
        )
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": ticket},
        ],
        "temperature": temperature,
        "top_p": top_p,
        "max_completion_tokens": cap,
    }
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
    return payload


def validate_output(text):
    """Validate syntax, exact keys, category and nonempty reason."""
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        return False, None
    if not isinstance(data, dict) or set(data) != {"category", "reason"}:
        return False, None
    if data["category"] not in ("billing", "technical", "other"):
        return False, None
    if not isinstance(data["reason"], str) or not data["reason"].strip():
        return False, None
    return True, data["category"]


def offline_response(payload, ticket_key):
    # Synthetic examples only. No real model inference or usage numbers.
    if "response_format" in payload:
        text = json.dumps({"category": ticket_key, "reason": "Example ticket category."})
    else:
        text = "I would send this ticket to the support team."
    return {"choices": [{"message": {"content": text}, "finish_reason": "stop"}]}


def live_response(payload, key):
    if not key or key == "your_api_key_here":
        raise RuntimeError("Missing Groq key. Follow Day 0 or use --offline.")
    request = Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=30) as response:
            return json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"Groq HTTP {exc.code}. Check key, model, supported settings or quota; use --offline if needed.") from None
    except (URLError, TimeoutError, ValueError, OSError):
        raise RuntimeError("Could not read the Groq response. Use --offline or try later.") from None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=["baseline", "candidate"], default="baseline")
    parser.add_argument("--ticket", choices=list(TICKETS), default="billing")
    parser.add_argument("--model", help="Optional supported model ID")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    key, default_model = ("", "offline-example") if args.offline else config()
    payload = build_payload(args.case, TICKETS[args.ticket], args.model or default_model)
    print("REQUEST (no secrets):")
    print(json.dumps(payload, indent=2))
    try:
        start = time.perf_counter()
        data = offline_response(payload, args.ticket) if args.offline else live_response(payload, key)
        elapsed = time.perf_counter() - start
        choice = data["choices"][0]
        output = choice["message"].get("content") or ""
    except (RuntimeError, KeyError, IndexError, TypeError) as exc:
        print("ERROR:", str(exc))
        return 1
    valid, category = validate_output(output)
    print("\nRESPONSE:", "[SYNTHETIC FIXTURE]" if args.offline else "[LIVE]")
    print(output or "(No visible text; check completion cap.)")
    print("Finish reason:", choice.get("finish_reason", "not reported"))
    print("Schema valid:", valid)
    print("Correct category:", valid and category == args.ticket)
    usage = data.get("usage") or {}
    for label in ("prompt_tokens", "completion_tokens", "total_tokens"):
        print(f"{label}: {usage.get(label, 'not reported')}")
    print("Elapsed seconds:", "N/A (offline)" if args.offline else round(elapsed, 3))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
