# List of names of students who scored 80 or more
students = [("Ajay", 75), ("Priya", 92), ("Alan", 81)]
names = [name for name, marks in students if marks >= 80]
print(names)  # ['Priya', 'Alan']

# Dictionary of names and marks for those same students
scores = {name: marks for name, marks in students if marks >= 80}
print(scores)  # {'Priya': 92, 'Alan': 81}