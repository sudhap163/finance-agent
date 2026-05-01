
from dataclasses import dataclass

from planner.planner import Planner
from executor.executor import Executor
from synthesizer.synthesizer import Synthesizer

@dataclass
class Agent:
    """
    Main agent class
    """

    planner: Planner
    executor: Executor
    synthesizer: Synthesizer

    def run(self, query: str) -> str:
        """
        Runs the agent
        """

        plan = self.planner.plan(query)
        tool_result = self.executor.execute(plan, query)
        final_answer = self.synthesizer.combine(query, tool_result)
        return final_answer
