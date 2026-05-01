
from agent.agent import Agent
from executor.executor import Executor
from llm.llm import LLM
from planner.planner import Planner
from synthesizer.synthesizer import Synthesizer
from tools.duckduckgo_search_tool import DuckDuckGoSearchTool

def build_agent() -> Agent:
    """
    Builds the agent
    """

    tools = {
        "search": DuckDuckGoSearchTool()
    }

    planner = Planner()
    executor = Executor(tools)

    # llm = LLM()
    llm = LLM(
        base_model_name="qwen/Qwen3-Base",   # or Mistral, Phi, etc.
        lora_path="./lora_adapter"                    # local or HF path
    )

    synthesizer = Synthesizer(llm)

    return Agent(planner, executor, synthesizer)

if __name__ == "__main__":
    agent = build_agent()

    query = "latest developments in quantum computing"
    result = agent.run(query)

    print("\n=== FINAL ANSWER ===\n")
    print(result)
