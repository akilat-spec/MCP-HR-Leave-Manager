from pydantic import BaseModel

class EmployeeLeave(BaseModel):
    employee_id: int
    first_name: str
    last_name: str
    leave_balance: int
