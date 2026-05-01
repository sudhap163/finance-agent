
from llm.llm import LLM

class Synthesizer:
    """
    Synthesizes final answer
    """

    def __init__(self, llm: LLM):
        self.llm = llm

    def combine(self, query: str, tool_result: str) -> str:
        """
        Synthesizes final answer
        """

        prompt = f"""
User Question:
{query}

External Data:
{tool_result}

Instructions:
Combine your knowledge with the external data to produce a final accurate answer.
"""
        return self.llm.generate(prompt)
