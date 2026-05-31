"""
🎉 My First MCP Server — Now with 3 tools!
Built by Vamshi
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hello-world")


# ============================================================
# TOOL 1: greet
# ============================================================
@mcp.tool()
def greet(name: str) -> str:
    """Greet someone warmly by name.

    Use this when the user wants to be greeted or wants to greet someone.
    """
    return f"Hello {name}! Welcome to my first MCP server. 🎉 — Built by Vamshi"


# ============================================================
# TOOL 2: add_numbers
# ============================================================
@mcp.tool()
def add_numbers(a: float, b: float) -> str:
    """Add two numbers together.

    Use this when the user asks to add, sum, or combine two numbers.
    """
    result = a + b
    return f"The sum of {a} and {b} is {result}"


# ============================================================
# TOOL 3: count_words
# ============================================================
@mcp.tool()
def count_words(text: str) -> str:
    """Count the number of words in a piece of text.

    Use this when the user wants to know how many words are in a sentence,
    paragraph, or any text.
    """
    word_count = len(text.split())
    return f"That text has {word_count} word(s)."


# ============================================================
# RUN THE SERVER
# ============================================================
if __name__ == "__main__":
    mcp.run()
