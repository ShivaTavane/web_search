import os
import agentops
from agentops.sdk.decorators import agent, operation, tool, trace


def main():
    """Main entry point for the web search application."""
    # Initialize AgentOps with API key from environment variable
    api_key = os.getenv("AGENTOPS_API_KEY", "YOUR_API_KEY")
    agentops.init(
        api_key=api_key,
        tags=["web-search", "main-workflow"],
        trace_name="Web Search Application"
    )
    
    print("AgentOps initialized successfully!")
    print("Web search application ready.")


if __name__ == "__main__":
    main()