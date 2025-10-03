from fastmcp import FastMCP
import mysql.connector
import os

mcp = FastMCP("LeaveManager")

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASS", ""),
        database=os.getenv("DB_NAME", "leave_db")
    )

@mcp.tool()
def get_leave_balance(first_name: str, last_name: str):
    """Get leave balance using employee name"""
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute(
        "SELECT leave_balance FROM employees WHERE first_name=%s AND last_name=%s",
        (first_name, last_name)
    )
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row

@mcp.tool()
def get_leave_history(first_name: str, last_name: str):
    """Get leave history using employee name"""
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT lh.* 
        FROM leave_history lh
        JOIN employees e ON lh.employee_id = e.id
        WHERE e.first_name=%s AND e.last_name=%s
    """, (first_name, last_name))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

@mcp.tool()
def generate_leave_summary(first_name: str, last_name: str):
    """Generate leave summary report by employee name"""
    balance = get_leave_balance(first_name, last_name)
    history = get_leave_history(first_name, last_name)
    total_taken = len(history)
    return {
        "employee_name": f"{first_name} {last_name}",
        "leave_balance": balance["leave_balance"] if balance else 0,
        "total_leaves_taken": total_taken,
        "policy_note": "Max 24 annual leaves. Carry forward allowed upto 12 days."
    }

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    mcp.run(port=port)
