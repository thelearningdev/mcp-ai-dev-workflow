# Homework Project

This project demonstrates a simple FastMCP assistant with basic tools.

## Available Tools

- **add(a: int, b: int) -> int**: Returns the sum of two integers.
- **scrape(url: str) -> str**: Scrapes the given webpage using the Jina AI summarizer and returns the content as markdown.

## Usage Example

```python
from fastmcp import FastMCP
from scrape_web import scrape_webpage

mcp = FastMCP("Demo 🚀")

@mcp.tool
def add(a: int, b: int) -> int:
    return a + b

@mcp.tool
def scrape(url: str) -> str:
    return scrape_webpage(url)

if __name__ == "__main__":
    # Test the scraping tool
    content = scrape("https://example.com")
    print(f"Scraped {len(content)} characters")
    mcp.run()
```

Run the script with `python code/homework/main.py` to start the FastMCP server and see the tool in action.
