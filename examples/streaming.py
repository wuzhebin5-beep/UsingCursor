"""Streaming call: print Claude's reply token-by-token as it is generated."""

import sys

from claude_client import ClaudeClient


def main() -> None:
    client = ClaudeClient()
    prompt = "写一首关于秋天的四行短诗。"
    for chunk in client.stream(prompt):
        sys.stdout.write(chunk)
        sys.stdout.flush()
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
