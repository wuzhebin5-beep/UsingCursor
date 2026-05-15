# UsingCursor

这个仓库现在包含一个最小可用的 Claude 调用示例：`claude_demo.py`。

## 快速开始

1. 设置 Anthropic API Key：

```bash
export ANTHROPIC_API_KEY="你的key"
```

2. （可选）设置模型和最大 token：

```bash
export CLAUDE_MODEL="claude-3-5-sonnet-latest"
export CLAUDE_MAX_TOKENS="256"
```

3. 调用 Claude：

```bash
python3 claude_demo.py "请总结一下这段文本的重点"
```

如果不传 prompt，脚本会使用默认中文提示词。

## 脚本说明

- 仅依赖 Python 标准库（不需要额外安装 SDK）。
- 使用 Anthropic Messages API：`POST https://api.anthropic.com/v1/messages`。
- 从响应中的 `content` 文本块提取并输出结果。
