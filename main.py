import agentops
from agentops.sdk.decorators import agent, operation, tool, trace

agentops.init("YOUR_API_KEY", tags=["web_search", "demo"], trace_name="Web Search Application")

@tool(name="WebSearchTool", cost=0.05)
def web_search(query: str) -> str:
    return f"Search results for: {query}"

@agent(name="WebSearchAgent")
class WebSearchAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id

    @operation
    def perform_search(self, query: str):
        search_result = web_search(query)
        return f"Agent {self.agent_id} found: {search_result}"

    @operation
    def process_results(self, results: str) -> str:
        processed_result = results.upper()
        return processed_result

@trace(name="WebSearchWorkflow", tags=["main-workflow"])
def main_workflow(search_query: str):
    search_agent = WebSearchAgent(agent_id="search-agent-001")
    raw_results = search_agent.perform_search(search_query)
    processed_results = search_agent.process_results(raw_results)
    return processed_results

if __name__ == "__main__":
    result = main_workflow("python web scraping")
    print(result)