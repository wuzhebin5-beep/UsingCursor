#!/usr/bin/env python3
"""Minimal Claude Messages API CLI using the Python standard library."""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any
from urllib import error, request

API_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_VERSION = "2023-06-01"
DEFAULT_MODEL = "claude-sonnet-4-20250514"
DEFAULT_MAX_TOKENS = 1024


def build_payload(
    prompt: str,
    model: str,
    max_tokens: int,
    system: str | None = None,
    temperature: float | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        payload["system"] = system
    if temperature is not None:
        payload["temperature"] = temperature
    return payload


def extract_text(response_json: dict[str, Any]) -> str:
    parts: list[str] = []
    for block in response_json.get("content", []):
        if block.get("type") == "text":
            parts.append(block.get("text", ""))
    return "".join(parts).strip()


def call_claude(
    api_key: str,
    prompt: str,
    model: str,
    max_tokens: int,
    system: str | None = None,
    temperature: float | None = None,
) -> dict[str, Any]:
    payload = build_payload(
        prompt=prompt,
        model=model,
        max_tokens=max_tokens,
        system=system,
        temperature=temperature,
    )
    body = json.dumps(payload).encode("utf-8")
    req = request.Request(
        API_URL,
        data=body,
        method="POST",
        headers={
            "content-type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": ANTHROPIC_VERSION,
        },
    )
    with request.urlopen(req) as response:
        return json.loads(response.read().decode("utf-8"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Send a prompt to Claude via Anthropic Messages API."
    )
    parser.add_argument(
        "prompt",
        nargs="?",
        help="Prompt text. If omitted, the script reads from stdin.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Claude model to use (default: {DEFAULT_MODEL}).",
    )
    parser.add_argument(
        "--system",
        help="Optional system prompt.",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=DEFAULT_MAX_TOKENS,
        help=f"Maximum output tokens (default: {DEFAULT_MAX_TOKENS}).",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        help="Optional sampling temperature.",
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="Print the raw JSON response instead of extracted text.",
    )
    return parser.parse_args()


def read_prompt(prompt_arg: str | None) -> str:
    if prompt_arg:
        return prompt_arg.strip()
    if sys.stdin.isatty():
        raise ValueError("Provide a prompt argument or pipe prompt text into stdin.")
    return sys.stdin.read().strip()


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY is not set.", file=sys.stderr)
        return 1

    try:
        prompt = read_prompt(args.prompt)
        if not prompt:
            raise ValueError("Prompt is empty.")

        response_json = call_claude(
            api_key=api_key,
            prompt=prompt,
            model=args.model,
            max_tokens=args.max_tokens,
            system=args.system,
            temperature=args.temperature,
        )
    except ValueError as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1
    except error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"Claude API error ({exc.code}): {body}", file=sys.stderr)
        return 1
    except error.URLError as exc:
        print(f"Network error: {exc.reason}", file=sys.stderr)
        return 1

    if args.raw:
        print(json.dumps(response_json, indent=2, ensure_ascii=False))
        return 0

    text = extract_text(response_json)
    if not text:
        print(json.dumps(response_json, indent=2, ensure_ascii=False))
        return 0

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
