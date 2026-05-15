# UsingCursor — 调用 Claude 能力的起步项目

一个最小可用的脚手架，演示如何通过官方 [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) 调用 Claude 的能力，包括单轮问答、多轮对话和流式输出。

## 目录结构

```
.
├── claude_client.py          # 封装好的 ClaudeClient（ask / chat / stream）
├── examples/
│   ├── single_turn.py        # 单轮调用示例
│   ├── multi_turn_chat.py    # 终端交互式多轮聊天
│   └── streaming.py          # 流式输出示例
├── requirements.txt
├── .env.example              # 复制为 .env 并填入你的 API Key
└── .gitignore
```

## 快速开始

1. **创建虚拟环境并安装依赖**

   ```bash
   python -m venv .venv
   source .venv/bin/activate          # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **配置 API Key**

   复制 `.env.example` 为 `.env`，然后填入你的密钥：

   ```bash
   cp .env.example .env
   ```

   ```dotenv
   ANTHROPIC_API_KEY=sk-ant-xxx...
   ANTHROPIC_MODEL=claude-sonnet-4-5
   ```

   API Key 可在 [console.anthropic.com](https://console.anthropic.com/) 获取。

3. **运行示例**

   ```bash
   python examples/single_turn.py
   python examples/multi_turn_chat.py
   python examples/streaming.py
   ```

## 在你自己的代码里使用

```python
from claude_client import ClaudeClient

client = ClaudeClient()

print(client.ask("用一句话解释相对论。"))

reply = client.chat([
    {"role": "user", "content": "你好"},
    {"role": "assistant", "content": "你好！有什么可以帮您？"},
    {"role": "user", "content": "推荐一本书。"},
])
print(reply)

for chunk in client.stream("写一首关于春天的诗。"):
    print(chunk, end="", flush=True)
```

## 可调参数

`ClaudeClient` 构造函数支持以下参数：

| 参数         | 默认值                                      | 说明                                |
| ------------ | ------------------------------------------- | ----------------------------------- |
| `api_key`    | 读取 `ANTHROPIC_API_KEY` 环境变量           | 你的 API 密钥                       |
| `model`      | `ANTHROPIC_MODEL` 环境变量或 `claude-sonnet-4-5` | 使用的模型 ID                       |
| `system`     | `"You are a concise, helpful assistant."`   | 系统提示词                          |
| `max_tokens` | `1024`                                      | 单次回复的最大 token 数             |

## 常见模型

- `claude-opus-4-5` — 旗舰，最高能力
- `claude-sonnet-4-5` — 平衡性能与成本（推荐）
- `claude-haiku-4-5` — 快速、轻量

> 模型名称会随版本更新；请以 [官方文档](https://docs.anthropic.com/en/docs/about-claude/models) 为准。

## 故障排查

- **`ANTHROPIC_API_KEY is not set`**：确保 `.env` 已配置，或在 shell 中 `export ANTHROPIC_API_KEY=...`。
- **`401 Unauthorized`**：检查 Key 是否正确、是否已激活账户额度。
- **`model_not_found`**：把 `.env` 中 `ANTHROPIC_MODEL` 改为可用的模型 ID。
