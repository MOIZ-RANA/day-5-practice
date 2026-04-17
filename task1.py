# Create a function get_high_paid_employees(employee_list)
# Return names of employees whose "salary" is greater than 50000
# Use try/except to handle missing "salary" key
# 👉 Bonus: Print the employee name if salary is missing
def get_high_paid_employees(employee_list):
    for emp in employee_list:
        try:
            if emp["salary"]>500:
                print(emp["name"])
        except KeyError: 
            print("Emp with missing salary:", emp.get("name","unknown"))
    return employee_list

employees = [
    {"name": "Ubaid"},
    {"name": "Ali", "salary": 600},
    {"name": "Ahmed","salary": 900},
    {"name": "Alayan", "salary": 300}
]
get_high_paid_employees(employees)