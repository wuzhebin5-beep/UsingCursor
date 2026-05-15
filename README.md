# UsingCursor

## 在这里调用 Claude

这个仓库现在提供了一个最小可用的 Claude CLI 示例：`claude_cli.py`。

它直接调用 Anthropic 的 Messages API，不依赖第三方库，适合先快速打通能力。

### 1. 准备 API Key

先在终端里设置环境变量：

```bash
export ANTHROPIC_API_KEY="your_api_key"
```

### 2. 直接发一句话给 Claude

```bash
python3 claude_cli.py "请用中文总结一下 Claude 能做什么"
```

### 3. 使用 system prompt

```bash
python3 claude_cli.py \
  --system "你是一个严谨的代码助手" \
  "帮我解释一下 Python 的装饰器"
```

### 4. 从 stdin 传入长文本

```bash
printf "请把这段内容整理成要点" | python3 claude_cli.py
```

### 5. 查看原始 JSON 响应

```bash
python3 claude_cli.py --raw "返回一个 JSON 示例"
```

### 常用参数

- `--model`：指定 Claude 模型，默认是 `claude-sonnet-4-20250514`
- `--system`：设置 system prompt
- `--max-tokens`：设置最大输出 token 数
- `--temperature`：设置采样温度
- `--raw`：输出原始响应 JSON

### 文件说明

- `claude_cli.py`：Claude 调用入口

### 代码里如何复用

如果你想把它集成到自己的 Python 代码里，可以直接复用其中这几个函数：

- `build_payload(...)`
- `call_claude(...)`
- `extract_text(...)`

后续如果你希望我继续把 Claude 接成：

- Web API
- 前端页面按钮
- 项目里的业务服务
- 多轮对话封装

我可以直接继续帮你补上。 
