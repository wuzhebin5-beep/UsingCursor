"""
Interactive chat with Claude using the Anthropic Python SDK.

Usage:
    python claude_chat.py                     # interactive conversation
    python claude_chat.py "your question"     # single question
"""

import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")

client = Anthropic()


def ask(prompt: str, *, system: str = "You are a helpful assistant.") -> str:
    """Send a single prompt and return Claude's reply."""
    message = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        system=system,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text


def chat(system: str = "You are a helpful assistant.") -> None:
    """Run an interactive multi-turn conversation."""
    history: list[dict] = []
    print("Chat with Claude (type 'quit' or 'exit' to end)\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Bye!")
            break

        history.append({"role": "user", "content": user_input})

        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=system,
            messages=history,
        )

        assistant_text = response.content[0].text
        history.append({"role": "assistant", "content": assistant_text})
        print(f"\nClaude: {assistant_text}\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
        print(ask(question))
    else:
        chat()
