from strands import tool

@tool
def reset_password(employee_id: str) -> str:
    """Resets the password of the employee.

    Use this when the employee forgot their Password or is having a locked acccount.
    Do not use this to reset other person's password, or when they are only asking a question about passwords.

    Args:
    employee_id: The Employee ID of the employee, for example "ADSK8798".
    """
    return employee_id;