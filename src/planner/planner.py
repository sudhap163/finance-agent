
from typing import Dict, Any

class Planner:
    """
    Decides whether tool usage is needed
    """

    def plan(self, query: str) -> Dict[str, Any]:
        """
        Decides whether tool usage is needed
        """

        # Simple heuristic (can be replaced by LLM)
        if any(word in query.lower() for word in ["latest", "current", "news", "today"]):
            return {"use_tool": True, "tool_name": "search"}
        else:
            return {"use_tool": False}
