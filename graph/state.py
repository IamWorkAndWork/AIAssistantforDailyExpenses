"""
State Schema - The data structure passed between nodes.
"""
from typing import List, Annotated
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """
    The state of the agent.
    
    Attributes:
        messages: The conversation history (auto-appended).
        intent: The classified intent of the user's last message.
    """
    messages: Annotated[List[BaseMessage], add_messages]
    intent: str
