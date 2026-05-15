#!/usr/bin/env python3
"""
Minimal Claude API invocation example using only the Python standard library.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request


API_URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = "claude-3-5-sonnet-latest"


def build_payload(prompt: str, model: str, max_tokens: int) -> dict:
    return {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }


def call_claude(prompt: str, model: str, max_tokens: int) -> str:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("Missing ANTHROPIC_API_KEY environment variable.")

    payload = build_payload(prompt=prompt, model=model, max_tokens=max_tokens)
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Claude API HTTP error {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Claude API request failed: {exc.reason}") from exc

    parsed = json.loads(body)
    content = parsed.get("content", [])
    text_blocks = [block.get("text", "") for block in content if block.get("type") == "text"]
    return "\n".join(part for part in text_blocks if part).strip()


def main() -> int:
    prompt = " ".join(sys.argv[1:]).strip() or "请用一句话介绍 Claude。"
    model = os.getenv("CLAUDE_MODEL", DEFAULT_MODEL)
    max_tokens = int(os.getenv("CLAUDE_MAX_TOKENS", "256"))

    try:
        result = call_claude(prompt=prompt, model=model, max_tokens=max_tokens)
    except Exception as exc:  # noqa: BLE001
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
