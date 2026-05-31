# 🎉 Hello MCP Server

My first MCP (Model Context Protocol) server built in Python.

A simple server demonstrating the MCP pattern with 3 tools that Claude can call:

## 🛠️ Tools

- **`greet(name)`** — Greets someone warmly by name
- **`add_numbers(a, b)`** — Adds two numbers together
- **`count_words(text)`** — Counts the number of words in a piece of text

## 📋 Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) package manager

## 🚀 Setup

```bash
# Install dependencies
uv sync

# Run the server
uv run python server.py
```

## 🔌 Connect to Claude Desktop

Add this to your Claude Desktop config (`~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "hello-world": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/hello-mcp",
        "run",
        "python",
        "server.py"
      ]
    }
  }
}
```

Restart Claude Desktop and ask: *"Use the greet tool, my name is Vamshi"*

## 🧠 Built with

- Python 3.11
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [uv](https://docs.astral.sh/uv/) for package management

---

Built by [Vamshi Varma Pusapati](https://github.com/vamshivarma558) 🚀
