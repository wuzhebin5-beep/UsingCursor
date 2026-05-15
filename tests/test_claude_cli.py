import io
import unittest
from unittest import mock

import claude_cli


class ClaudeCliTests(unittest.TestCase):
    def test_build_payload_with_optional_fields(self) -> None:
        payload = claude_cli.build_payload(
            prompt="hello",
            model="claude-test",
            max_tokens=256,
            system="be helpful",
            temperature=0.3,
        )

        self.assertEqual(payload["model"], "claude-test")
        self.assertEqual(payload["max_tokens"], 256)
        self.assertEqual(payload["system"], "be helpful")
        self.assertEqual(payload["temperature"], 0.3)
        self.assertEqual(
            payload["messages"],
            [{"role": "user", "content": "hello"}],
        )

    def test_extract_text_joins_text_blocks_only(self) -> None:
        text = claude_cli.extract_text(
            {
                "content": [
                    {"type": "text", "text": "Hello"},
                    {"type": "tool_use", "name": "lookup"},
                    {"type": "text", "text": " world"},
                ]
            }
        )

        self.assertEqual(text, "Hello world")

    def test_read_prompt_uses_stdin_when_argument_missing(self) -> None:
        fake_stdin = io.StringIO("prompt from stdin\n")
        with mock.patch("sys.stdin", fake_stdin):
            self.assertEqual(claude_cli.read_prompt(None), "prompt from stdin")


if __name__ == "__main__":
    unittest.main()
