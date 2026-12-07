"""Small, dependency-free Groq adapter for Day 0."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = "openai/gpt-oss-20b"


def config():
    values = {}
    path = ROOT / ".env"
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip('"').strip("'")
    return (os.getenv("GROQ_API_KEY") or values.get("GROQ_API_KEY", ""),
            os.getenv("GROQ_MODEL") or values.get("GROQ_MODEL") or DEFAULT_MODEL)


def ask(system_prompt, question, offline=False):
    if offline:
        return ("[OFFLINE FIXTURE] An API lets one program request data or actions from another program. This is not a live model response.", None)
    key, model = config()
    if not key or key == "your_api_key_here":
        raise RuntimeError("Missing API key. Create .env from .env.example; never share the key.")
    payload = {"model": model, "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}], "max_completion_tokens": 512}
    request = Request("https://api.groq.com/openai/v1/chat/completions",
                      data=json.dumps(payload).encode(),
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=30) as response:
            data = json.load(response)
    except HTTPError as exc:
        hints = {401: "Check or regenerate your API key.", 403: "Check model permissions and account access.", 404: "Check the model ID in .env.", 400: "Check the model ID or request settings.", 429: "Free-tier rate limit; wait or use --offline."}
        raise RuntimeError(f"Groq HTTP {exc.code}: {hints.get(exc.code, 'Try again later or use --offline.')}") from None
    except (URLError, TimeoutError):
        raise RuntimeError("Could not connect to Groq. Check internet or use --offline.") from None
    except (ValueError, OSError):
        raise RuntimeError("Could not read the Groq response. Try again or use --offline.") from None
    try:
        text = data["choices"][0]["message"]["content"]
        if not text:
            raise ValueError("Empty response")
        return text, data.get("usage", {}).get("total_tokens")
    except (KeyError, IndexError, TypeError, ValueError):
        raise RuntimeError("Groq returned no usable text. Try again or select another supported model.") from None
