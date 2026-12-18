# employee_mcp_server.py

from mcp.server import FastMCP
import math

# Create MCP server
mcp = FastMCP("Employee Management System")

# List to store employee details
employees = []


# ----------------------------------
# Helper function: Find employee
# ----------------------------------

def find_employee(employee_id):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return None


# ----------------------------------
# Helper function: Validate salary
# ----------------------------------

def validate_salary(salary):
    if not math.isfinite(salary) or salary <= 0:
        return False

    return True


# ----------------------------------
# 1. Add Employee
# ----------------------------------

@mcp.tool()
def add_employee(
    employee_id: int,
    name: str,
    department: str,
    salary: float
) -> str:
    """Add a new employee with ID, name, department and salary."""

    # Validate employee ID
    if employee_id <= 0:
        return "Error: Employee ID must be a positive integer."

    # Check duplicate ID
    if find_employee(employee_id):
        return "Error: Employee ID already exists."

    # Validate name
    if not name.strip():
        return "Error: Employee name cannot be empty."

    # Validate department
    if not department.strip():
        return "Error: Department cannot be empty."

    # Validate salary
    if not validate_salary(salary):
        return "Error: Salary must be a positive number."

    # Store employee details
    employee = {
        "id": employee_id,
        "name": name.strip(),
        "department": department.strip(),
        "salary": float(salary)
    }

    employees.append(employee)

    return (
        "Employee added successfully!\n"
        f"ID: {employee_id}\n"
        f"Name: {name.strip()}\n"
        f"Department: {department.strip()}\n"
        f"Salary: {salary:.2f}"
    )


# ----------------------------------
# 2. View All Employees
# ----------------------------------

@mcp.tool()
def view_employees() -> str:
    """Display all employee records."""

    if not employees:
        return "No employee records found."

    result = "EMPLOYEE DETAILS\n"
    result += "-" * 45 + "\n"

    for employee in employees:
        result += (
            f"ID: {employee['id']}\n"
            f"Name: {employee['name']}\n"
            f"Department: {employee['department']}\n"
            f"Salary: {employee['salary']:.2f}\n"
        )

        result += "-" * 45 + "\n"

    return result


# ----------------------------------
# 3. Search Employee by ID
# ----------------------------------

@mcp.tool()
def search_employee(employee_id: int) -> str:
    """Search for an employee using their employee ID."""

    if employee_id <= 0:
        return "Error: Employee ID must be positive."

    employee = find_employee(employee_id)

    if employee is None:
        return "Employee not found."

    return (
        "EMPLOYEE FOUND\n"
        f"ID: {employee['id']}\n"
        f"Name: {employee['name']}\n"
        f"Department: {employee['department']}\n"
        f"Salary: {employee['salary']:.2f}"
    )


# ----------------------------------
# 4. Update Employee Salary
# ----------------------------------

@mcp.tool()
def update_salary(
    employee_id: int,
    new_salary: float
) -> str:
    """Update the salary of an existing employee using their ID."""

    if employee_id <= 0:
        return "Error: Employee ID must be positive."

    if not validate_salary(new_salary):
        return "Error: New salary must be a positive number."

    employee = find_employee(employee_id)

    if employee is None:
        return "Error: Employee not found."

    old_salary = employee["salary"]

    employee["salary"] = float(new_salary)

    return (
        "Salary updated successfully!\n"
        f"Employee ID: {employee_id}\n"
        f"Employee Name: {employee['name']}\n"
        f"Old Salary: {old_salary:.2f}\n"
        f"New Salary: {new_salary:.2f}"
    )


# ----------------------------------
# 5. Delete Employee
# ----------------------------------

@mcp.tool()
def delete_employee(employee_id: int) -> str:
    """Delete an employee record using their employee ID."""

    if employee_id <= 0:
        return "Error: Employee ID must be positive."

    employee = find_employee(employee_id)

    if employee is None:
        return "Error: Employee not found."

    employees.remove(employee)

    return (
        "Employee deleted successfully!\n"
        f"Deleted Employee ID: {employee_id}\n"
        f"Employee Name: {employee['name']}"
    )


# ----------------------------------
# Start MCP Server
# ----------------------------------

if __name__ == "__main__":
    mcp.run()