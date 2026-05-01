
from typing import Dict, Any
from tools.tool import Tool

class Executor:
    """
    Executes tools
    """

    def __init__(self, tools: Dict[str, Tool]):
        self.tools = tools

    def execute(self, plan: Dict[str, Any], query: str) -> str:
        """
        Executes tool if needed
        """

        if plan.get("use_tool"):
            tool_name = plan["tool_name"]
            tool = self.tools.get(tool_name)
            if tool:
                return tool.run(query)
        return ""
