students = [("Ajay", 75), ("Priya", 92), ("Alan", 81)]

marks_by_name = {name: marks for name, marks in students}

print(marks_by_name)           # {'Ajay': 75, 'Priya': 92, 'Alan': 81}
print(marks_by_name["Priya"])  # 92
