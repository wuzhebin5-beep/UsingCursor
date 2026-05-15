"""
Tool-use (function calling) example with Claude.

Demonstrates how to let Claude call custom functions and use the results.

Usage:
    python claude_tools.py "What's the weather in Beijing?"
"""

import json
import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")

client = Anthropic()

TOOLS = [
    {
        "name": "get_weather",
        "description": "Get current weather for a given city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "City name, e.g. 'Beijing'",
                },
            },
            "required": ["city"],
        },
    },
]


def get_weather(city: str) -> dict:
    """Stub implementation — replace with a real weather API call."""
    return {
        "city": city,
        "temperature": "22°C",
        "condition": "Partly cloudy",
        "humidity": "58%",
    }


TOOL_DISPATCH = {
    "get_weather": lambda args: get_weather(args["city"]),
}


def ask_with_tools(prompt: str) -> str:
    """Send a prompt that may trigger tool use, execute tools, and return the final answer."""
    messages: list[dict] = [{"role": "user", "content": prompt}]

    response = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        tools=TOOLS,
        messages=messages,
    )

    while response.stop_reason == "tool_use":
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                fn = TOOL_DISPATCH.get(block.name)
                result = fn(block.input) if fn else {"error": f"Unknown tool: {block.name}"}
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result, ensure_ascii=False),
                    }
                )

        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})

        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            tools=TOOLS,
            messages=messages,
        )

    for block in response.content:
        if hasattr(block, "text"):
            return block.text
    return ""


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} \"your question\"")
        sys.exit(1)
    print(ask_with_tools(" ".join(sys.argv[1:])))
