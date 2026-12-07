import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from shared.llm_client import ask, config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    print("Python:", sys.version.split()[0])
    if sys.version_info < (3, 11):
        print("FAIL: Python 3.11 or newer required.")
        return 1
    print("PASS: Python version")
    print("PASS: repository imports")
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=ROOT)
    if result.returncode:
        return 1
    print("PASS: automated offline tests")
    if args.offline:
        print("SKIP: live Groq connection (offline mode)")
        print("OFFLINE READY - live API not verified")
        return 0
    key, model = config()
    if not key:
        print("FAIL: missing GROQ_API_KEY; create .env from .env.example")
        return 1
    print("PASS: API key configured (hidden)")
    print("Model:", model)
    try:
        answer, tokens = ask("You are a helpful assistant.", "Reply with one short greeting.")
    except RuntimeError as exc:
        print("FAIL:", exc)
        return 1
    print("PASS: live Groq response received")
    print("Total tokens:", tokens if tokens is not None else "not reported")
    print("READY FOR DAY 1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
