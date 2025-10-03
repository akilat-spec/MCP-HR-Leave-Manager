from database import get_connection
from models import EmployeeLeave

def get_leave_balance(employee_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT employee_id, first_name, last_name, leave_balance FROM employee WHERE employee_id=%s",
        (employee_id,)
    )
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    if row:
        return EmployeeLeave(**row)
    return None

def get_all_leave_balances():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT employee_id, first_name, last_name, leave_balance FROM employee")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [EmployeeLeave(**row) for row in rows]
