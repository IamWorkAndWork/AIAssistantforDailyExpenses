"""
Tools - The "Hands" of the Agent.
These functions connect the agent to the external API (MCP Concept).
"""
import httpx
from typing import Literal
from langchain_core.tools import tool

API_URL = "http://127.0.0.1:8000"


# ============================================
# TOOL 1: Intent Classification
# ============================================
@tool
def classify_intent(intent: Literal["add", "query", "general"]) -> str:
    """
    Classifies the user's intent into one of three categories.
    
    Args:
        intent: The classified intent.
            - "add": User wants to ADD or RECORD a new expense
            - "query": User wants to ASK about or VIEW their expenses
            - "general": Greetings or topics NOT related to expenses
    """
    return intent


# ============================================
# TOOL 2: Add Expense
# ============================================
@tool
def add_expense_api(amount: float, category: str, description: str) -> str:
    """
    Adds a new expense to the database.
    
    Args:
        amount: The cost of the expense in dollars.
        category: The category (e.g., "food", "transport", "entertainment").
        description: A brief description of the expense.
    """
    try:
        response = httpx.post(
            f"{API_URL}/expenses/",
            json={
                "amount": amount,
                "category": category,
                "description": description
            },
            timeout=10.0
        )
        response.raise_for_status()
        return f"✅ Added: ${amount} for {category} ({description})"
    except Exception as e:
        return f"❌ Error: {str(e)}"


# ============================================
# TOOL 3: Query Expenses
# ============================================
@tool
def query_expenses_api(category: str = None) -> str:
    """
    Retrieves expenses from the database.
    
    Args:
        category: Optional category to filter by (e.g., "food").
    """
    try:
        params = {"category": category} if category else {}
        response = httpx.get(
            f"{API_URL}/expenses/",
            params=params,
            timeout=10.0
        )
        response.raise_for_status()
        data = response.json()
        if not data:
            return "📭 No expenses found."
        
        result = "📋 Expenses:\n"
        for exp in data:
            result += f"  - ${exp['amount']} | {exp['category']} | {exp['description']}\n"
        return result
    except Exception as e:
        return f"❌ Error: {str(e)}"


# ============================================
# TOOL 4: Get Summary
# ============================================
@tool
def get_expense_summary_api() -> str:
    """
    Gets a summary of total spending.
    """
    try:
        response = httpx.get(f"{API_URL}/expenses/summary", timeout=10.0)
        response.raise_for_status()
        data = response.json()
        
        result = f"💰 Total Spending: ${data['total']}\n"
        if data['by_category']:
            result += "📊 By Category:\n"
            for cat, amt in data['by_category'].items():
                result += f"  - {cat}: ${amt}\n"
        return result
    except Exception as e:
        return f"❌ Error: {str(e)}"


# ============================================
# Export ALL tools in one list
# ============================================
ALL_TOOLS = [
    classify_intent,      # For router
    add_expense_api,      # For expense agent
    query_expenses_api,   # For expense agent
    get_expense_summary_api  # For expense agent
]

