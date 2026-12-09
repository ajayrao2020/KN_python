class Student:
    school_name = "Narayana School"  # Shared by all students

    def __init__(self, name):
        self.name = name  # Each student has their own name


student1 = Student("Ajay")
student2 = Student("Priya")

print(student1.name)         # Ajay
print(student2.name)         # Priya

print(student1.school_name)  # Green Valley School
print(student2.school_name)  # Green Valley School