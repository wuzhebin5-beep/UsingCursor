"""Single-turn call: ask Claude one question and print the reply."""

from claude_client import ClaudeClient


def main() -> None:
    client = ClaudeClient()
    answer = client.ask("用三点解释什么是大语言模型。")
    print(answer)


if __name__ == "__main__":
    main()
