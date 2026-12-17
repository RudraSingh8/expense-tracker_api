from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

app = FastAPI()

# Temporary list to store expenses in memory
expenses = []

# Shape of the incoming JSON (just like your curl -d payload)
class Expense(BaseModel):
    title: str
    amount: float =Field(gt=0)
    category: str = "general"

# GET: Return all saved expenses
@app.get("/expenses")
def get_expenses(category: str | None = None):
    if category:
        return [e for e in expenses if e.category == category]
    return expenses
    
# POST: Save a new expense
@app.post("/expenses", status_code=201)
def add_expense(expense: Expense):
    expenses.append(expense)
    return expense

@app.get("/expenses/total")
def expense_total():
    total = 0
    for e in expenses:
        total += e.amount
    return {"count": len(expenses), "total": total}
    
@app.get("/expenses/{index}")
def get_expense(index: int):
    if index < 0 or index >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    return expenses[index]

        
    