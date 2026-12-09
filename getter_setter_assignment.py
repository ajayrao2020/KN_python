class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks  # Calls the setter, even during creation

    @property
    def marks(self):
        return self._marks  # Getter reads the stored value

    @marks.setter
    def marks(self, new_marks):
        if not 0 <= new_marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")

        self._marks = new_marks  # Setter stes the validated value


student = Student("Ajay", 75)

print(student.marks)  # Getter runs and prints 75

student.marks = 90    # Setter runs and saves 90
print(student.marks)  # Getter runs and prints 90

try:
    student.marks = 120  # Setter raises ValueError
except ValueError as error:
    print(error)

print(student.marks)  # Still 90

'''
Code	                What Python does
Student("Ajay", 75) 	__init__ assigns self.marks = 75, so the setter validates and stores the starting value.
student.marks	        The getter returns the value stored in self._marks.
student.marks = 90	    The setter receives 90 as new_marks and saves it.
student.marks = 120	    The setter raises ValueError before updating _marks, so the previous value stays at 90.
'''