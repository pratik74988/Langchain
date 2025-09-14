from langchain.tools.tavily_search import TavilySearchResults

def get_profile_urls_tavily(name: str):
    """Searches for linkdein or Twitter Profile Page."""
    search = TavilySearchResults()
    res = search.run(f"{name}")
    return res

