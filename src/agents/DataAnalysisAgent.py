from .base_agent import BaseAgent
from ..tools.data_analysis_tool import DataAnalysisTool
from ..prompts.data_analysis_prompts import DATA_ANALYSIS_SYSTEM_PROMPT

class DataAnalysisAgent(BaseAgent):
    """
    An agent specialized in interpreting data analysis requests and executing
    the necessary Python code via the DataAnalysisTool.
    """
    def __init__(self, llm_client, coordinator):
        super().__init__(
            name="DataAnalysisAgent",
            description="Analyzes data, generates visualizations, and provides statistical summaries using Python (Pandas/Matplotlib).",
            system_prompt=DATA_ANALYSIS_SYSTEM_PROMPT,
            llm_client=llm_client,
            coordinator=coordinator
        )
        # The agent uses the DataAnalysisTool to perform the actual execution
        self.tools = [DataAnalysisTool(self.llm_client)]

    def run(self, task_prompt: str):
        """
        Executes the data analysis task.
        """
        self.log(f"Starting data analysis for task: {task_prompt}")
        
        # In a real OpenManus environment, the coordinator would pass the task to this agent,
        # and the agent would use its LLM to call the 'load_data' or 'analyze_and_visualize' tool function.
        
        # For this demonstration, we simulate the readiness of the agent.
        
        return f"Data analysis task received. The agent is ready to use the DataAnalysisTool to process the request: {task_prompt}"

# Note: The actual tool-calling logic is handled by the BaseAgent's parent class logic
# and the LLM's ability to generate the correct tool call based on the system prompt.
