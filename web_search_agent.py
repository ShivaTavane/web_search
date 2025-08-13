import os
import agentops
from agentops.sdk.decorators import agent, operation, tool, trace


@agent(name="WebSearchAgent")
class WebSearchAgent:
    """Example agent class with AgentOps instrumentation."""
    
    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        
    @operation
    def process_query(self, query: str) -> str:
        """Process a search query and return formatted results."""
        processed_query = query.strip().lower()
        return f"Processed query: {processed_query}"
    
    @operation
    def analyze_results(self, results: list) -> dict:
        """Analyze search results and extract insights."""
        analysis = {
            "total_results": len(results),
            "has_results": len(results) > 0,
            "summary": f"Found {len(results)} results"
        }
        return analysis


@tool(name="WebSearchTool", cost=0.05)
def web_search(query: str) -> list:
    """Simulate web search functionality."""
    # This is a mock implementation
    mock_results = [
        f"Result 1 for '{query}'",
        f"Result 2 for '{query}'",
        f"Result 3 for '{query}'"
    ]
    return mock_results


@tool(name="DataProcessingTool", cost=0.02)
def process_data(data: str) -> str:
    """Process raw data into structured format."""
    processed_result = data.upper().strip()
    return f"PROCESSED: {processed_result}"


@trace(name="WebSearchWorkflow", tags=["search", "main-flow"])
def run_search_workflow(search_query: str) -> dict:
    """Main workflow for web search operations."""
    # Create agent instance
    search_agent = WebSearchAgent(agent_id="search-001")
    
    # Process the query
    processed_query = search_agent.process_query(search_query)
    
    # Perform web search
    search_results = web_search(processed_query)
    
    # Analyze results
    analysis = search_agent.analyze_results(search_results)
    
    # Process additional data
    processed_data = process_data(f"Search completed for: {search_query}")
    
    return {
        "query": search_query,
        "processed_query": processed_query,
        "results": search_results,
        "analysis": analysis,
        "processed_data": processed_data
    }


def run_manual_trace_example():
    """Example of manual trace management."""
    custom_trace = agentops.start_trace(
        name="ManualSearchWorkflow", 
        tags=["manual", "custom"]
    )
    
    try:
        agent = WebSearchAgent(agent_id="manual-001")
        result = agent.process_query("manual search example")
        search_results = web_search("manual query")
        analysis = agent.analyze_results(search_results)
        
        agentops.end_trace(custom_trace, end_state="Success")
        return {
            "result": result,
            "search_results": search_results,
            "analysis": analysis
        }
    except Exception as e:
        if custom_trace:
            agentops.end_trace(custom_trace, end_state="Fail")
        raise


def initialize_agentops_for_workflow():
    """Initialize AgentOps for individual workflow tracking."""
    api_key = os.getenv("AGENTOPS_API_KEY", "YOUR_API_KEY")
    agentops.init(
        api_key=api_key,
        auto_start_session=False,
        tags=["workflow", "individual-session"]
    )


if __name__ == "__main__":
    # Initialize AgentOps
    api_key = os.getenv("AGENTOPS_API_KEY", "YOUR_API_KEY")
    agentops.init(
        api_key=api_key,
        tags=["web-search", "example"],
        trace_name="Web Search Agent Example"
    )
    
    # Run decorated workflow
    print("Running decorated workflow...")
    result = run_search_workflow("machine learning tutorials")
    print(f"Workflow result: {result}")
    
    # Run manual trace example
    print("\nRunning manual trace example...")
    manual_result = run_manual_trace_example()
    print(f"Manual trace result: {manual_result}")