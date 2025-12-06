"""
Main Graph - The "Skeleton".
Assembles all nodes and edges into a working LangGraph.
"""
from langgraph.graph import StateGraph, START, END

from graph.state import AgentState
from graph.nodes import (
    router_node, 
    process_classification,
    expense_agent, 
    general_agent, 
    tool_node  # ONE tool node for ALL tools!
)


# ============================================
# Conditional Functions
# ============================================

def should_call_tools(state: AgentState) -> str:
    """Check if any node wants to call a tool."""
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return "continue"


def route_intent(state: AgentState) -> str:
    """Routes based on the classified intent."""
    if state["intent"] in ["add", "query"]:
        return "expense_agent"
    return "general_agent"


# ============================================
# Build the Graph
# ============================================

builder = StateGraph(AgentState)

# Add Nodes
builder.add_node("router", router_node)
builder.add_node("tools", tool_node)  # ONE tool node!
builder.add_node("process_classification", process_classification)
builder.add_node("expense_agent", expense_agent)
builder.add_node("general_agent", general_agent)

# Start → Router
builder.add_edge(START, "router")

# Router → Tools (to execute classify_intent)
builder.add_conditional_edges(
    "router",
    should_call_tools,
    {
        "tools": "tools",
        "continue": "process_classification"
    }
)

# After classification tool → Process result
builder.add_edge("tools", "process_classification")

# Process Classification → Route to Agent
builder.add_conditional_edges(
    "process_classification",
    route_intent,
    {
        "expense_agent": "expense_agent",
        "general_agent": "general_agent"
    }
)

# Expense Agent → Tools (for API calls) or END
builder.add_conditional_edges(
    "expense_agent",
    should_call_tools,
    {
        "tools": "tools",
        "continue": END
    }
)

# General Agent → END
builder.add_edge("general_agent", END)

# Compile
graph = builder.compile()
