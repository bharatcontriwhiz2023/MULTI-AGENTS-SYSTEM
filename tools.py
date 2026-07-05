from langchain.tools import tool
from dotenv import load_dotenv
from tavily import TavilyClient
from bs4 import BeautifulSoup
from rich import print
import os
import requests
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Returns Titles, URLs and Snippets."""
    result = tavily.search(query=query, max_results=5)
    out = []

    for r in result["results"]:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    return "\n------\n".join(out)

# print(web_search.invoke("What is the recent news of khan sir?"))

@tool
def scrape_tool(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading.""" 
    try: 
        resp = requests.get(url, timeout=8, headers = {'User-Agent': 'Mozilla/5.0'})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "header", "footer", "nav", "aside"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Error occurred while scraping the URL.{str(e)}"
    
# print(scrape_tool.invoke("https://www.bbc.com/sport/cricket/live/c937gdj0p07t"))