import agentops
from agentops.sdk.decorators import agent, operation, tool

agentops.init(auto_start_session=False, tags=["web_search", "manual_trace"])

@tool(name="DataProcessingTool", cost=0.02)
def process_data(data: str) -> str:
    return f"Processed: {data}"

@agent(name="ProcessingAgent")
class ProcessingAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id

    @operation
    def analyze_data(self, data: str):
        return f"Agent {self.agent_id} analyzed: {data}"

def manual_workflow_example(input_data: str):
    custom_trace = agentops.start_trace(name="ManualProcessingWorkflow", tags=["manual-flow"])
    
    try:
        processing_agent = ProcessingAgent(agent_id="processing-agent-001")
        analysis_result = processing_agent.analyze_data(input_data)
        processed_data = process_data(analysis_result)
        
        agentops.end_trace(custom_trace, end_state="Success")
        return processed_data
        
    except Exception as e:
        if custom_trace:
            agentops.end_trace(custom_trace, end_state="Fail")
        raise

def separate_workflow_example(task_description: str):
    tracer = agentops.start_trace(trace_name="SeparateWorkflow", tags=["separate", "workflow"])
    
    try:
        agent = ProcessingAgent("separate-agent-001")
        result = agent.analyze_data(task_description)
        agentops.end_trace(tracer, end_state="Success")
        return result
    except Exception as e:
        agentops.end_trace(tracer, end_state="Fail")
        raise

if __name__ == "__main__":
    result1 = manual_workflow_example("sample data for processing")
    print(f"Manual workflow result: {result1}")
    
    result2 = separate_workflow_example("another task to process")
    print(f"Separate workflow result: {result2}")