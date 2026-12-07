# LangChain DeepSeek Demo

一个最简单的 LangChain 示例：调用 DeepSeek 模型回答一个问题，然后打印回复。

## 环境要求

- Python 3.11 或更高版本
- [uv](https://docs.astral.sh/uv/)（用来安装依赖和运行程序）
- 一个 DeepSeek API key，可以在 [DeepSeek 开放平台](https://platform.deepseek.com/api_keys) 创建

## 快速开始

1. 安装依赖：

   ```bash
   uv sync
   ```

2. 在项目根目录的 `.env` 文件里填上你的 key（没有这个文件就新建一个）：

   ```
   DEEPSEEK_API_KEY=sk-...
   ```

3. 运行：

   ```bash
   uv run main.py
   ```

## 代码说明

```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # 从 .env 读取 DEEPSEEK_API_KEY

model = init_chat_model("deepseek:deepseek-flash")

response = model.invoke("用一句话介绍一下 LangChain")
print(response.text)
```

- `load_dotenv()`：把 `.env` 里的变量读进环境变量。
- `init_chat_model("deepseek:deepseek-flash")`：创建聊天模型。字符串的格式是 `提供商:模型名`。
- `model.invoke(...)`：发送一条消息，返回模型的回复。
- `response.text`：取出回复里的文字。

## 更换模型

修改 `init_chat_model` 里的字符串就可以，例如：

```python
model = init_chat_model("deepseek:deepseek-v4-pro")
```

DeepSeek 目前提供 `deepseek-flash`（更便宜）和 `deepseek-v4-pro` 两个模型，最新列表以 [DeepSeek 官方文档](https://api-docs.deepseek.com/quick_start/pricing) 为准。

## 项目结构

```
.
├── main.py          # 示例代码
├── pyproject.toml   # 项目配置和依赖
├── uv.lock          # 锁定的依赖版本
├── .env             # API key（不会提交到 git）
└── .gitignore
```

## 常见问题

**报错 `DEEPSEEK_API_KEY must be set`**

没有读到 key。检查 `.env` 是否在项目根目录，以及 `DEEPSEEK_API_KEY=` 后面有没有填值。

**`.env` 里改了 key 但没有生效**

`load_dotenv()` 不会覆盖已经存在的环境变量。如果终端里已经设置过 `DEEPSEEK_API_KEY`，会优先用终端里的值。可以先执行 `unset DEEPSEEK_API_KEY` 再运行。

**报错 `No module named 'langchain.chat_models'; 'langchain' is not a package`**

不要把自己的文件命名为 `langchain.py`，这会挡住真正的 `langchain` 包，导致导入失败。
