#lamba functions 
students = [("Ajay", 75), ("Priya", 92), ("Alan", 81)]

by_marks = sorted(students, key=lambda student: student[1])

print(by_marks)