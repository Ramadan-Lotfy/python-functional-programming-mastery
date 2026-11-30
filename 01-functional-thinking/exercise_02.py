employees = [
    {"name": "Ahmed", "salary": 5000},
    {"name": "Mohamed", "salary": 8000},
    {"name": "Ali", "salary": 3000},
    {"name": "Omar", "salary": 10000},
]

high_earners = [employee["name"] for employee in employees if employee["salary"] >= 5000]
print(high_earners)