#import module_day1_01
from module_day1_01 import count_students
students = ["Ajay", "Alan", "Priya"]
#total = module_day1_01.count_students(students)
total = count_students(students)
print(f"Total students: {total}")