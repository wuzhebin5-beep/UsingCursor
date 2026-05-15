# UsingCursor

使用 Anthropic Python SDK 调用 Claude 能力的示例项目，涵盖以下场景：

| 脚本 | 功能 |
|---|---|
| `claude_chat.py` | 单轮问答 & 多轮交互对话 |
| `claude_stream.py` | 流式输出（token 逐个到达即打印） |
| `claude_tools.py` | Tool Use / Function Calling |
| `claude_vision.py` | 图片理解（本地文件或 URL） |

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

复制示例文件并填入你的 Anthropic API Key：

```bash
cp .env.example .env
# 编辑 .env，将 your-api-key-here 替换为真实的 key
```

也可以直接通过环境变量设置：

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

### 3. 运行

**单次提问：**

```bash
python claude_chat.py "什么是量子计算？"
```

**交互式多轮对话：**

```bash
python claude_chat.py
```

**流式输出：**

```bash
python claude_stream.py "用简单的语言解释相对论"
```

**Tool Use（函数调用）：**

```bash
python claude_tools.py "北京今天的天气怎么样？"
```

**图片理解：**

```bash
python claude_vision.py photo.png "描述一下这张图片"
python claude_vision.py https://example.com/img.jpg "图里有什么？"
```

## 配置

通过环境变量可以切换模型（默认 `claude-sonnet-4-20250514`）：

```bash
export CLAUDE_MODEL="claude-sonnet-4-20250514"
```

## 项目结构

```
.
├── README.md
├── requirements.txt
├── .env.example
├── claude_chat.py       # 单轮 & 多轮对话
├── claude_stream.py     # 流式输出
├── claude_tools.py      # Tool Use / Function Calling
└── claude_vision.py     # 图片理解
```
