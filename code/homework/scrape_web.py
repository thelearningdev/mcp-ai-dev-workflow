import requests

def scrape_webpage(url: str) -> str:
    """Scrape the content of a webpage and return it as markdown"""
    jina_url = f"https://r.jina.ai/{url}"
    response = requests.get(jina_url)
    return response.text

# Test the function
if __name__ == "__main__":
    content = scrape_webpage("https://github.com/alexeygrigorev/minsearch")
    print(f"Character count: {len(content)}")