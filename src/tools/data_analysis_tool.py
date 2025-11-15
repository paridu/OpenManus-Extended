import pandas as pd
import matplotlib.pyplot as plt
import io
import base64
from typing import Dict, Any

class DataAnalysisTool:
    """
    A tool for executing Python code to perform data analysis and visualization
    using Pandas and Matplotlib.
    """
    def __init__(self, llm_client=None):
        # llm_client is not strictly needed for the execution but kept for consistency
        self.llm_client = llm_client
        self.dataframes: Dict[str, pd.DataFrame] = {}

    def load_data(self, file_path: str, df_name: str = "df") -> str:
        """
        Loads a CSV file into a Pandas DataFrame and stores it internally.
        
        :param file_path: The absolute path to the CSV file.
        :param df_name: The name to assign to the DataFrame (default is 'df').
        :return: A string summary of the loaded DataFrame (e.g., shape, columns).
        """
        try:
            df = pd.read_csv(file_path)
            self.dataframes[df_name] = df
            info = io.StringIO()
            df.info(buf=info)
            return f"Successfully loaded data from '{file_path}' into DataFrame '{df_name}'.\nShape: {df.shape}\nColumns:\n{df.columns.tolist()}\nInfo:\n{info.getvalue()}"
        except Exception as e:
            return f"Error loading data: {e}"

    def analyze_and_visualize(self, code: str, df_name: str = "df") -> Dict[str, Any]:
        """
        Executes Python code to analyze the DataFrame and generate a visualization.
        
        :param code: The Python code to execute (must use the DataFrame named by df_name).
        :param df_name: The name of the DataFrame to use in the code.
        :return: A dictionary containing the analysis result (text or image base64).
        """
        if df_name not in self.dataframes:
            return {"status": "error", "message": f"DataFrame '{df_name}' not loaded. Please use load_data first."}

        # Prepare the execution environment
        exec_globals = {
            'pd': pd,
            'plt': plt,
            df_name: self.dataframes[df_name],
            'io': io,
            'base64': base64,
            'result_text': None,
            'result_image_base64': None
        }

        # Wrap the code to capture output and potential visualization
        wrapped_code = f"""
try:
    # User code execution
    {code}
    
    # Check for plot and save it to base64
    if plt.get_fignums():
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        result_image_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()
    
    # Capture any print output as result_text (simplified)
    # In a real system, stdout would be redirected. Here we rely on explicit assignment.
    if 'result_text' not in locals():
        result_text = "Code executed successfully. No explicit text result or plot was generated."

except Exception as e:
    result_text = f"Execution Error: {{e}}"
"""
        
        try:
            exec(wrapped_code, exec_globals)
            
            result = {
                "status": "success",
                "text_output": exec_globals.get('result_text', 'Code executed successfully.'),
                "image_base64": exec_globals.get('result_image_base64')
            }
            
            if result["image_base64"]:
                result["text_output"] = "Code executed successfully. Image visualization generated."
            
            return result
            
        except Exception as e:
            return {"status": "error", "message": f"Critical Execution Error: {e}"}

    def execute(self, **kwargs) -> Dict[str, Any]:
        """
        The main execution method for the tool.
        The LLM is expected to call either load_data or analyze_and_visualize.
        """
        # This tool is complex and would typically be called by a specialized Agent
        # which decides which function to call based on the user's request.
        # For the coordinator, we'll assume the LLM calls the specific function.
        
        # Since the coordinator only calls tool.generate_image(**tool_args) or tool.generate_extension(**tool_args)
        # we need to make sure the LLM calls the specific function.
        
        # In a real OpenManus, the LLM would call the specific function directly.
        # We will assume the LLM calls 'analyze_and_visualize' as the main action.
        
        if 'code' in kwargs:
            return self.analyze_and_visualize(kwargs['code'], kwargs.get('df_name', 'df'))
        elif 'file_path' in kwargs:
            return self.load_data(kwargs['file_path'], kwargs.get('df_name', 'df'))
        else:
            return {"status": "error", "message": "Invalid call to DataAnalysisTool. Must specify 'code' or 'file_path'."}

# Note: In a real OpenManus, this tool would inherit from BaseTool and be registered.
# We are simplifying the structure for the mock environment.
