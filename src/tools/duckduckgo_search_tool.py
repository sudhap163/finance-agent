
import requests
from tools.tool import Tool

class DuckDuckGoSearchTool(Tool):
    """
    DuckDuckGo search tool
    """

    def run(self, query: str) -> str:
        url = "https://api.duckduckgo.com/"
        params = {
            "q": query,
            "format": "json",
            "no_redirect": 1,
            "no_html": 1
        }

        try:
            response = requests.get(url, params=params)
            data = response.json()

            abstract = data.get("AbstractText", "")
            related = data.get("RelatedTopics", [])

            snippets = [abstract] if abstract else []

            for topic in related[:3]:
                if isinstance(topic, dict) and "Text" in topic:
                    snippets.append(topic["Text"])

            return "\n".join(snippets) if snippets else "No useful results found."

        except Exception as e:
            return f"Search error: {str(e)}"
