import os
import json
from dotenv import load_dotenv

# .env file se keys load karna
load_dotenv()

class SmartMCPBridge:
    def __init__(self, config_path):
        self.config_path = config_path
        # JSON file se mapping uthana
        with open(self.config_path, 'r') as f:
            self.config = json.load(f)

    def get_tool_credentials(self, tool_name):
        """Tool ka naam do, aur ye .env se uski secure info nikal lega"""
        server_info = self.config.get("mcpServers", {}).get(tool_name)
        
        if not server_info:
            return "Tool not found in config!"

        prefix = server_info.get("env_prefix")
        
        # .env se dynamic values uthana
        api_key = os.getenv(f"{prefix}_API_KEY") or os.getenv(f"{prefix}_PAT")
        url = os.getenv(f"{prefix}_URL")

        return {
            "tool": tool_name,
            "url": url,
            "auth": "Securely Loaded from .env" if api_key else "Missing Key!"
        }

# --- Testing the Bridge ---
bridge = SmartMCPBridge("./mcp/mcp_config.json")

# Claude jab GitHub ka poochega:
github_info = bridge.get_tool_credentials("github")
print(f"Bridge Action: Connecting {github_info['tool']} via {github_info['url']}")

# Claude jab Context7 ka poochega:
ctx_info = bridge.get_tool_credentials("context7")
print(f"Bridge Action: Connecting {ctx_info['tool']} via {ctx_info['url']}")