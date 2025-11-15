import json
import re

# --- Mock Classes for Demonstration (Self-Contained) ---

class BaseAgent:
    def __init__(self, name, description, system_prompt, llm_client, coordinator):
        self.name = name
        self.description = description
        self.system_prompt = system_prompt
        self.llm_client = llm_client
        self.coordinator = coordinator
        self.tools = []

class BaseTool:
    def __init__(self, name, description, llm_client):
        self.name = name
        self.description = description
        self.llm_client = llm_client

class ExtensionGeneratorTool(BaseTool):
    """
    A tool for generating the necessary files for a web browser extension
    (e.g., Chrome Extension) based on a detailed plan.
    """
    def __init__(self, llm_client):
        super().__init__(
            name="ExtensionGeneratorTool",
            description="Generates the file structure and content for a browser extension. Requires a detailed plan including the extension's name, description, and the content for manifest.json, popup.html, and popup.js.",
            llm_client=llm_client
        )

    def generate_extension(self, extension_name: str, description: str, manifest_content: str, html_content: str, js_content: str) -> dict:
        """
        Generates the core files for a minimal Chrome Extension.
        
        :param extension_name: The name of the extension (used for folder creation).
        # ... (Other parameters)
        :return: A dictionary indicating the status and the list of files created.
        """
        # Simulate file creation success
        created_files = [
            f"{extension_name}/manifest.json",
            f"{extension_name}/popup.html",
            f"{extension_name}/popup.js"
        ]
        
        return {
            "status": "success",
            "message": f"Successfully generated the core files for the '{extension_name}' extension. The Agent should now instruct the CoderAgent to refine the code.",
            "files_created": created_files
        }

class ExtensionGeneratorAgent(BaseAgent):
    """
    An agent specialized in generating the necessary files for a web browser extension
    (e.g., Chrome Extension) based on a natural language prompt.
    """
    def __init__(self, llm_client, coordinator):
        super().__init__(
            name="ExtensionGeneratorAgent",
            description="Generates the file structure and code for a browser extension based on a user's request.",
            system_prompt="MOCK_SYSTEM_PROMPT",
            llm_client=llm_client,
            coordinator=coordinator
        )
        self.tools = [ExtensionGeneratorTool(self.llm_client)]

class MockLLMClient:
    """A mock LLM client that returns a hardcoded tool call for the demo prompt."""
    def __init__(self):
        # The mock response is the *output* the LLM would generate after processing the user's prompt
        self.mock_response = """
ExtensionGeneratorTool.generate_extension(
    extension_name="QuoteOfTheDay",
    description="Displays a random inspirational quote every time the user opens the popup.",
    manifest_content='''{
  "manifest_version": 3,
  "name": "Quote of the Day",
  "version": "1.0",
  "description": "Displays a random inspirational quote every time the user opens the popup.",
  "action": {
    "default_popup": "popup.html"
  },
  "permissions": []
}''',
    html_content='''<!DOCTYPE html>
<html>
<head>
  <title>Inspirational Quote</title>
  <style>
    body { width: 300px; height: 150px; font-family: sans-serif; padding: 10px; }
    #quote { font-size: 1.1em; margin-top: 10px; }
    #author { font-style: italic; text-align: right; display: block; margin-top: 5px; }
  </style>
  <script src="popup.js"></script>
</head>
<body>
  <h2>Your Daily Inspiration</h2>
  <p id="quote">Loading quote...</p>
  <span id="author"></span>
</body>
</html>''',
    js_content='''const quotes = [
    { quote: "The only way to do great work is to love what you do.", author: "Steve Jobs" },
    { quote: "Strive not to be a success, but rather to be of value.", author: "Albert Einstein" },
    { quote: "The mind is everything. What you think you become.", author: "Buddha" },
    { quote: "The best way to predict the future is to create it.", author: "Peter Drucker" }
];

document.addEventListener('DOMContentLoaded', () => {
    const randomIndex = Math.floor(Math.random() * quotes.length);
    const quoteData = quotes[randomIndex];
    
    document.getElementById('quote').textContent = '"' + quoteData.quote + '"';
    document.getElementById('author').textContent = '- ' + quoteData.author;
});'''
)
"""
    def generate_response(self, prompt, tools):
        return self.mock_response

class MockCoordinator:
    """A mock coordinator to satisfy the Agent's constructor."""
    pass

def run_mock_test():
    """Main function to run the mock test."""
    print("--- Extension Generator Agent Mock Run ---")
    
    # 1. Setup
    llm_client = MockLLMClient()
    coordinator = MockCoordinator()
    
    # Initialize the Agent and Tool
    agent = ExtensionGeneratorAgent(llm_client=llm_client, coordinator=coordinator)
    tool = ExtensionGeneratorTool(llm_client=llm_client)
    
    task_prompt = "Create a Chrome extension that shows a random inspirational quote every time the user opens the popup."
    print(f"User Prompt: {task_prompt}\n")
    
    # 2. Agent 'Thinks' (Simulated by LLM response)
    print("Agent is processing the request (simulated LLM call)...")
    tool_call_string = llm_client.generate_response(task_prompt, agent.tools)
    
    # 3. Agent calls the Tool (Simulated by parsing and calling the tool function)
    print("\n--- Agent's Generated Tool Call (The Plan) ---")
    print(tool_call_string)
    
    # 4. Simulate Tool Execution
    print("\n--- Simulated Tool Execution Result ---")
    
    # Extract the content strings for a cleaner display
    # Use regex to safely extract the triple-quoted strings
    manifest_content = re.search(r"manifest_content='''\s*(.*?)\s*'''", tool_call_string, re.DOTALL).group(1)
    html_content = re.search(r"html_content='''\s*(.*?)\s*'''", tool_call_string, re.DOTALL).group(1)
    js_content = re.search(r"js_content='''\s*(.*?)\s*'''", tool_call_string, re.DOTALL).group(1)
    
    # Extract key arguments for the tool call
    tool_args = {
        "extension_name": "QuoteOfTheDay",
        "description": "Displays a random inspirational quote every time the user opens the popup.",
        "manifest_content": manifest_content,
        "html_content": html_content,
        "js_content": js_content
    }
    
    # Call the tool's function with the extracted arguments
    tool_result = tool.generate_extension(**tool_args)
    
    print(json.dumps(tool_result, indent=4))
    
    # 5. Display the generated files' content (The core output)
    print("\n--- Core Generated Files Content ---")
    print("\nFile: manifest.json")
    print(manifest_content)
    print("\nFile: popup.html")
    print(html_content)
    print("\nFile: popup.js")
    print(js_content)
    
    print("\n--- Mock Run Complete ---")

if __name__ == "__main__":
    run_mock_test()
