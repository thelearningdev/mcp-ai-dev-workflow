# main.py
from fastmcp import FastMCP
import requests
import os
import zipfile
from pathlib import Path
import minsearch
import re

# Give your server a descriptive name
mcp = FastMCP("Homework MCP Server")

# Global variables for the search index
documents = []
index = None

def initialize_search_index():
    """Downloads and indexes the FastMCP documentation."""
    global documents, index
    
    print("Initializing search index...")
    
    # Download the zip file if it doesn't exist
    url = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
    zip_path = "main.zip"

    if not os.path.exists(zip_path):
        print("Downloading FastMCP documentation...")
        response = requests.get(url)
        with open(zip_path, "wb") as f:
            f.write(response.content)

    # Process all zip files
    for zip_file in Path(".").glob("*.zip"):
        with zipfile.ZipFile(zip_file, "r") as zip_ref:
            for file_info in zip_ref.infolist():
                if file_info.filename.endswith((".md", ".mdx")):
                    # Remove the first part of the path
                    parts = file_info.filename.split("/", 1)
                    if len(parts) > 1:
                        clean_path = parts[1]
                    else:
                        clean_path = file_info.filename
                    
                    # Read the file content
                    with zip_ref.open(file_info) as f:
                        content = f.read().decode("utf-8")
                        documents.append({
                            "content": content,
                            "filename": clean_path
                        })

    # Create the index
    index = minsearch.Index(
        text_fields=["content", "filename"],
        keyword_fields=[]
    )

    index.fit(documents)
    print(f"Search index initialized with {len(documents)} documents.")

# --- MCP Tools ---

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool
def scrape_webpage(url: str) -> str:
    """Scrape the content of a webpage and return it as markdown."""
    jina_url = f"https://r.jina.ai/{url}"
    response = requests.get(jina_url)
    response.raise_for_status()  # Raise an exception for bad status codes
    return response.text

@mcp.tool
def count_characters(text: str) -> int:
    """Count the number of characters in a given text."""
    return len(text)

@mcp.tool
def count_word_occurrences(text: str, word: str) -> int:
    """Count how many times a specific word appears in a text (case-insensitive)."""
    text_lower = text.lower()
    word_lower = word.lower()
    
    # Use regex to find whole word matches
    pattern = r'\b' + re.escape(word_lower) + r'\b'
    matches = re.findall(pattern, text_lower)
    
    return len(matches)

@mcp.tool
def search_docs(query: str) -> str:
    """Search through the fastmcp documentation for a given query."""
    global index
    
    if index is None:
        initialize_search_index()
    
    results = index.search(
        query=query,
        boost_dict={"filename": 2.0},
        num_results=5
    )
    
    output = []
    for result in results:
        output.append(f"Filename: {result['filename']}")
        # Show a snippet of the content
        output.append(f"Content Snippet: {result['content'][:200].replace(chr(10), ' ')}...")
        output.append("---")
    
    return "\n".join(output)

def count_data_on_site(url: str) -> int:
    """Fetch page via scrape_webpage and count occurrences of 'data'."""
    content = scrape_webpage(url)
    return count_word_occurrences(content, "data")

if __name__ == "__main__":
    # Initialize the index on startup so it's ready for the first search
    initialize_search_index()
    print("Starting MCP server...")
    mcp.run()