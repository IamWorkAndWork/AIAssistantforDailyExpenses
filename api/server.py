"""
Expense Manager API Server
The "Body" - FastAPI server that acts as the source of truth.
Run with: uvicorn api.server:app --reload
"""
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Expense Manager API")

# Data Model
class Expense(BaseModel):
    amount: float
    category: str
    description: str

# In-memory Database
db: List[Expense] = []

@app.post("/expenses/")
def add_expense(expense: Expense):
    """Add a new expense to the database."""
    db.append(expense)
    return {"status": "success", "data": expense.model_dump()}

@app.get("/expenses/")
def get_expenses(category: Optional[str] = None):
    """Retrieve expenses. Optionally filter by category."""
    if category:
        return [e.model_dump() for e in db if e.category.lower() == category.lower()]
    return [e.model_dump() for e in db]

@app.get("/expenses/summary")
def get_summary():
    """Get total spending summary."""
    total = sum(e.amount for e in db)
    by_category = {}
    for e in db:
        by_category[e.category] = by_category.get(e.category, 0) + e.amount
    return {"total": total, "by_category": by_category}
