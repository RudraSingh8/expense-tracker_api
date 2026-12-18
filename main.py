from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

app = FastAPI()


expenses = []


class Expense(BaseModel):
    title: str
    amount: float =Field(gt=0)
    category: str = "general"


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

@app.delete("/expenses/{index}")
def delete_expense(index: int):
    if index < 0 or index >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    removed = expenses.pop(index)   
    return {"deleted": removed}



@app.put("/expenses/{index}")
def put_expense(index: int,updated: Expense):
    if index < 0 or index >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    expenses[index] = updated  
    return updated
    


class ExpenseUpdate(BaseModel):
    title: str | None = None
    amount: float | None = Field(default=None, gt=0)
    category: str | None = None   

@app.patch("/expenses/{index}")
def patch_expense(index: int, patch: ExpenseUpdate):
    if index < 0 or index >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    current = expenses[index]
    update_data = patch.model_dump(exclude_unset=True)
    updated = current.model_copy(update=update_data)
    expenses[index] = updated
    return updated
   