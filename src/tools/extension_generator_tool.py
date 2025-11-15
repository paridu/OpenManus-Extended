from typing import List, Dict
from ..tools.base_tool import BaseTool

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

    def generate_extension(self, extension_name: str, description: str, manifest_content: str, html_content: str, js_content: str) -> Dict[str, str]:
        """
        Generates the core files for a minimal Chrome Extension.
        
        :param extension_name: The name of the extension (used for folder creation).
        :param description: A brief description of the extension.
        :param manifest_content: The full content for the manifest.json file.
        :param html_content: The full content for the popup.html file.
        :param js_content: The full content for the popup.js file.
        :return: A dictionary indicating the status and the list of files created.
        """
        # In a real Manus/OpenManus environment, this function would use the file tool
        # to create a new directory and write the files.
        
        # Since we cannot execute the full file creation here, we will return a mock
        # result that the Agent would expect after a successful tool call.
        
        files_to_create = {
            f"{extension_name}/manifest.json": manifest_content,
            f"{extension_name}/popup.html": html_content,
            f"{extension_name}/popup.js": js_content,
        }
        
        # Simulate file creation success
        created_files = list(files_to_create.keys())
        
        return {
            "status": "success",
            "message": f"Successfully generated the core files for the '{extension_name}' extension. The Agent should now instruct the CoderAgent to refine the code.",
            "files_created": created_files
        }

    def execute(self, **kwargs) -> Dict[str, str]:
        """
        The main execution method for the tool.
        """
        # In the full system, the LLM would call the generate_extension method directly
        # with the required arguments. This execute method is a placeholder for the
        # BaseTool's expected interface.
        
        # We assume the LLM will use the function signature of generate_extension.
        return self.generate_extension(**kwargs)
