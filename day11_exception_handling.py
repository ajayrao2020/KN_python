#exception handing 
'''
Exception handling in Python
Exception handling lets your program respond to errors 
that happen while it is running. For example, 
if a user enters abc when your program expects a number, 
you can show a clear message and let them try again.
'''
#Start with try and except
try:
    age = int(input("Enter your age: "))
    print(f"You are {age} years old.")
except ValueError:
    print("Please enter a whole number, such as 25.")
print("*"*10)
#Handle different errors with different messages
try:
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))
    result = first / second

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("You cannot divide by zero.")

else:
    print(f"Result: {result}")
print("*"*10)

#Use finally for cleanup
'''
finally runs when Python leaves the try statement,
whether the operation succeeds or an exception occurs.
It is commonly used to release resources, such as closing a connection.
'''
try:
    number = int(input("Enter a whole number: "))
    print(f"You entered {number}.")
except ValueError:
    print("That input is invalid.")
finally:
    print("Input attempt finished.")

#Let the user try again with a while loop
def read_whole_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


age = read_whole_number("Enter your age: ")
print(f"Your age is {age}.")

#Raise an exception for your own rule
'''
Python accepts -5 as a valid integer. 
If your program requires a non-negative age,
you can raise an exception yourself.
'''
def validate_age(age):
    if age < 0:
        raise ValueError("Age must be zero or greater.")
    return age


try:
    print(validate_age(-5))
except ValueError as error:
    print(error)


'''
Common exceptions to remember
Exception	        Example	                    Meaning
ValueError	        int("abc")	                    The operation received an unsuitable value.
TypeError	        "Age: " + 25	                The operation cannot work with those types together.
ZeroDivisionError	10 / 0              	        The divisor is zero.
IndexError	        [10, 20][5]	                    The list index is out of range.
KeyError	        {"name": "Ajay"}["age"]	        The dictionary key is missing.
FileNotFoundError	open("hello.py", "r")
                    when the  file is missing	    Python could not find the file at that path.
'''

