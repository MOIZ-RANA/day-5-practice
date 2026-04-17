students = [
    {"name": "Ali", "marks": 80},
    {"name": "Ahmed", "marks": 45},
    {"name": "Sara", "marks": 90}
]
new=[x for x in students if x.get("marks")>50]
print(new)