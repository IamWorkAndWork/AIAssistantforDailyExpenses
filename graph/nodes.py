"""
Nodes - The "Brains" of the Agent.
Contains the logic for each node in the graph.
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from langgraph.prebuilt import ToolNode

# Import from sibling modules
from graph.state import AgentState
from graph.tools import ALL_TOOLS, classify_intent

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# LLM that can use expense tools (add, query, summary)
llm_with_tools = llm.bind_tools([t for t in ALL_TOOLS if t.name != "classify_intent"])

# LLM that MUST use classify_intent tool
llm_classifier = llm.bind_tools([classify_intent], tool_choice="classify_intent")


# ============================================
# System Prompts
# ============================================
ROUTER_PROMPT = """You are an intent classifier for an Expense Manager app.
Classify the user's message using the classify_intent tool.

Categories:
- "add": User is REPORTING a new expense (spent, bought, paid)
- "query": User is ASKING about their expenses (what did I spend, show, total)
- "general": Greetings or anything NOT about expenses

IMPORTANT: Questions about spending are "query", not "general"."""

EXPENSE_PROMPT = """You are an Expense Manager assistant.
You can help users:
1. Add expenses (use add_expense_api tool)
2. List expenses (use query_expenses_api tool)
3. Get spending summary (use get_expense_summary_api tool)

Be concise and helpful. Always confirm actions."""


# ============================================
# Node 1: Router (asks LLM to classify intent)
# ============================================
def router_node(state: AgentState) -> dict:
    """
    Asks LLM to classify user intent using classify_intent tool.
    Returns AIMessage with tool_calls.
    """
    last_msg = state["messages"][-1].content
    
    response = llm_classifier.invoke([
        SystemMessage(content=ROUTER_PROMPT),
        HumanMessage(content=last_msg)
    ])
    
    return {"messages": [response]}


# ============================================
# Node 2: Process Classification (extracts intent from tool result)
# ============================================
def process_classification(state: AgentState) -> dict:
    """
    Extracts the intent from the tool result.
    """
    last_msg = state["messages"][-1]
    
    if isinstance(last_msg, ToolMessage):
        intent = last_msg.content
    else:
        intent = "general"
    
    return {"intent": intent}


# ============================================
# Node 3: Expense Agent (uses API tools)
# ============================================
def expense_agent(state: AgentState) -> dict:
    """
    Specialist agent with access to expense tools.
    """
    messages = [SystemMessage(content=EXPENSE_PROMPT)] + state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}


# ============================================
# Node 4: General Agent (no tools)
# ============================================
def general_agent(state: AgentState) -> dict:
    """
    Handles general conversation.
    """
    system = SystemMessage(content="You are a helpful assistant. Keep responses brief.")
    messages = [system] + state["messages"]
    response = llm.invoke(messages)
    return {"messages": [response]}


# ============================================
# ONE Tool Node for ALL tools
# ============================================
tool_node = ToolNode(ALL_TOOLS)
