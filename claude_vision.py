"""
Vision example — send an image to Claude for analysis.

Usage:
    python claude_vision.py path/to/image.png "Describe this image"
    python claude_vision.py https://example.com/photo.jpg "What do you see?"
"""

import base64
import mimetypes
import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")

client = Anthropic()


def _image_content_block(source: str) -> dict:
    """Build an image content block from a local path or URL."""
    if source.startswith(("http://", "https://")):
        return {
            "type": "image",
            "source": {"type": "url", "url": source},
        }

    mime_type = mimetypes.guess_type(source)[0] or "image/png"
    with open(source, "rb") as f:
        data = base64.standard_b64encode(f.read()).decode()
    return {
        "type": "image",
        "source": {"type": "base64", "media_type": mime_type, "data": data},
    }


def ask_about_image(image_source: str, question: str) -> str:
    """Send an image with a question and return Claude's answer."""
    message = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": [
                    _image_content_block(image_source),
                    {"type": "text", "text": question},
                ],
            }
        ],
    )
    return message.content[0].text


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"Usage: python {sys.argv[0]} <image_path_or_url> \"your question\"")
        sys.exit(1)
    print(ask_about_image(sys.argv[1], " ".join(sys.argv[2:])))
