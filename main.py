from fastapi import FastAPI, HTTPException
from crud import get_leave_balance, get_all_leave_balances

app = FastAPI(title="MCP Leave Manager")

@app.get("/")
def root():
    return {"message": "Welcome to MCP Leave Manager"}

@app.get("/leaves")
def list_all_leaves():
    return get_all_leave_balances()

@app.get("/leave/{employee_id}")
def leave_by_employee(employee_id: int):
    leave = get_leave_balance(employee_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Employee not found")
    return leave
