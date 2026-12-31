import json

from strands import tool

@tool
def reset_password(employee_id: str) -> str:
    """Resets the password of the employee.

    Use this when the employee forgot their Password or is having a locked acccount.
    Do not use this to reset other person's password, or when they are only asking a question about passwords.

    Args:
        employee_id: The Employee ID of the employee, for example "ADSK8798".
    """
    return f"Password reset for {employee_id}."

@tool
def lookup_employee(employee_id: str) -> str:
    """Finds the employee with their employee id.

    Use this to check who the employee is before resetting a
    password or giving access.

    Args:
        employee_id: The ID of the employee, for example "E1001".
    """
    with open("data/employees.json") as file:
        employees = json.load(file)

    employee = employees.get(employee_id)

    if employee is None:
        return "There is no Employee with this employee id."

    return f"{employee['name']} works in {employee['team']} and the account is {employee['status']}."
    
    
    