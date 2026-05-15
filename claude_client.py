"""
Reusable Claude API client wrapper.

Provides three common calling patterns:
    1. ask(prompt)               -> single-turn synchronous reply
    2. chat(messages)            -> multi-turn conversation
    3. stream(prompt)            -> token-by-token streaming generator

Authentication uses the ANTHROPIC_API_KEY environment variable, loaded from
.env if present.
"""

from __future__ import annotations

import os
from typing import Generator, Iterable

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-5")
DEFAULT_MAX_TOKENS = 1024
DEFAULT_SYSTEM = "You are a concise, helpful assistant."


class ClaudeClient:
    """Thin wrapper around the official Anthropic SDK."""

    def __init__(
        self,
        api_key: str | None = None,
        model: str = DEFAULT_MODEL,
        system: str = DEFAULT_SYSTEM,
        max_tokens: int = DEFAULT_MAX_TOKENS,
    ) -> None:
        key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not set. Add it to your environment or a .env file."
            )
        self._client = Anthropic(api_key=key)
        self.model = model
        self.system = system
        self.max_tokens = max_tokens

    def ask(self, prompt: str) -> str:
        """Send a single user prompt and return the assistant's text reply."""
        response = self._client.messages.create(
            model=self.model,
            system=self.system,
            max_tokens=self.max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(block.text for block in response.content if block.type == "text")

    def chat(self, messages: Iterable[dict]) -> str:
        """Send a list of {role, content} messages and return the reply text."""
        response = self._client.messages.create(
            model=self.model,
            system=self.system,
            max_tokens=self.max_tokens,
            messages=list(messages),
        )
        return "".join(block.text for block in response.content if block.type == "text")

    def stream(self, prompt: str) -> Generator[str, None, None]:
        """Stream the response chunk-by-chunk as it is generated."""
        with self._client.messages.stream(
            model=self.model,
            system=self.system,
            max_tokens=self.max_tokens,
            messages=[{"role": "user", "content": prompt}],
        ) as stream:
            for text in stream.text_stream:
                yield text


if __name__ == "__main__":
    client = ClaudeClient()
    print(client.ask("用一句话介绍你自己。"))
