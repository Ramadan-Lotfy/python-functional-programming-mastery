employees = [
    {"name": "Ahmed", "salary": 5000, "department": "IT"},
    {"name": "Mohamed", "salary": 8000, "department": "HR"},
    {"name": "Ali", "salary": 3000, "department": "IT"},
    {"name": "Omar", "salary": 10000, "department": "IT"},
    {"name": "Sara", "salary": 7000, "department": "Finance"},
]

result = [
    employee["name"].upper()
    for employee in employees
    if employee["salary"] >= 5000 and employee["department"] == "IT"
]

print(result)