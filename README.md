# UsingCursor

## Call Claude from this workspace

This repository includes a minimal Python script for calling Claude through
Anthropic's Messages API. It uses only the Python standard library, so no
dependency installation is required.

### Configure credentials

Copy the example environment file and fill in your Anthropic API key:

```bash
cp .env.example .env
```

Then export the variables into your shell before running the script:

```bash
set -a
source .env
set +a
```

Do not commit `.env`; it is ignored by Git.

### Run a prompt

```bash
python3 scripts/call_claude.py "用三句话解释 Cursor Cloud Agent 的作用"
```

You can also pipe a prompt through standard input:

```bash
printf "Summarize what an API key is." | python3 scripts/call_claude.py
```

Optional settings:

- `ANTHROPIC_MODEL` or `--model`: Claude model name. Defaults to
  `claude-sonnet-4-6`.
- `ANTHROPIC_MAX_TOKENS` or `--max-tokens`: maximum response tokens. Defaults
  to `1024`.
- `ANTHROPIC_SYSTEM_PROMPT` or `--system`: optional system prompt.
