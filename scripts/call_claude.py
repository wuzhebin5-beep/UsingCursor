#!/usr/bin/env python3
"""Call Claude through Anthropic's Messages API.

This script intentionally uses only Python's standard library so the example can
run in a fresh checkout without installing dependencies.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any


ANTHROPIC_MESSAGES_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_VERSION = "2023-06-01"
DEFAULT_MODEL = "claude-sonnet-4-6"
DEFAULT_MAX_TOKENS = 1024


class ClaudeApiError(RuntimeError):
    """Raised when Anthropic returns an error response."""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Send a prompt to Claude using the Anthropic Messages API.",
    )
    parser.add_argument(
        "prompt",
        nargs="*",
        help="Prompt text. If omitted, the prompt is read from standard input.",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("ANTHROPIC_MODEL", DEFAULT_MODEL),
        help=(
            "Claude model to call. Defaults to ANTHROPIC_MODEL or "
            f"{DEFAULT_MODEL}."
        ),
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=int(os.environ.get("ANTHROPIC_MAX_TOKENS", DEFAULT_MAX_TOKENS)),
        help=(
            "Maximum tokens Claude may generate. Defaults to "
            "ANTHROPIC_MAX_TOKENS or 1024."
        ),
    )
    parser.add_argument(
        "--system",
        default=os.environ.get("ANTHROPIC_SYSTEM_PROMPT"),
        help="Optional system prompt. Defaults to ANTHROPIC_SYSTEM_PROMPT.",
    )
    return parser


def read_prompt(prompt_parts: list[str]) -> str:
    if prompt_parts:
        return " ".join(prompt_parts).strip()

    if sys.stdin.isatty():
        return ""

    return sys.stdin.read().strip()


def create_message(
    *,
    api_key: str,
    model: str,
    prompt: str,
    max_tokens: int,
    system_prompt: str | None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system_prompt:
        payload["system"] = system_prompt

    request = urllib.request.Request(
        ANTHROPIC_MESSAGES_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "x-api-key": api_key,
            "anthropic-version": ANTHROPIC_VERSION,
            "content-type": "application/json",
            "accept": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        raise ClaudeApiError(
            f"Anthropic API returned HTTP {error.code}: {body}"
        ) from error
    except urllib.error.URLError as error:
        raise ClaudeApiError(f"Could not reach Anthropic API: {error.reason}") from error


def extract_text(message: dict[str, Any]) -> str:
    text_parts: list[str] = []
    for block in message.get("content", []):
        if isinstance(block, dict) and block.get("type") == "text":
            text_parts.append(str(block.get("text", "")))
    return "\n".join(part for part in text_parts if part)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        parser.error("Set ANTHROPIC_API_KEY before calling Claude.")

    prompt = read_prompt(args.prompt)
    if not prompt:
        parser.error("Provide a prompt as arguments or pipe one through stdin.")

    if args.max_tokens <= 0:
        parser.error("--max-tokens must be greater than 0.")

    try:
        message = create_message(
            api_key=api_key,
            model=args.model,
            prompt=prompt,
            max_tokens=args.max_tokens,
            system_prompt=args.system,
        )
    except ClaudeApiError as error:
        print(error, file=sys.stderr)
        return 1

    output = extract_text(message)
    if not output:
        print(json.dumps(message, indent=2, ensure_ascii=False))
        return 0

    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
