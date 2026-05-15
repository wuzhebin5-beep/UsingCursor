"""
Streaming example — tokens are printed as they arrive.

Usage:
    python claude_stream.py "Explain quantum computing in simple terms"
"""

import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")

client = Anthropic()


def stream_ask(prompt: str, *, system: str = "You are a helpful assistant.") -> None:
    """Stream Claude's response token-by-token."""
    with client.messages.stream(
        model=MODEL,
        max_tokens=4096,
        system=system,
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} \"your question\"")
        sys.exit(1)
    stream_ask(" ".join(sys.argv[1:]))
