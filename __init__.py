
from duckduckgo_search import DDGS

def search_web(query: str, max_results: int = 5):
    '''Searches the web using DuckDuckGo and returns a list of result objects.'''
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=max_results))
        return results

def search_news(query: str, max_results: int = 5):
    '''Searches news articles using DuckDuckGo.'''
    with DDGS() as ddgs:
        results = list(ddgs.news(query, max_results=max_results))
        return results
