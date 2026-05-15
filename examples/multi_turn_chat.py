"""Interactive multi-turn chat loop in the terminal."""

from claude_client import ClaudeClient


def main() -> None:
    client = ClaudeClient(system="You are a helpful assistant. Respond in the user's language.")
    history: list[dict] = []
    print("Chat with Claude. Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user_input or user_input.lower() in {"exit", "quit"}:
            break

        history.append({"role": "user", "content": user_input})
        reply = client.chat(history)
        history.append({"role": "assistant", "content": reply})
        print(f"Claude: {reply}\n")


if __name__ == "__main__":
    main()
