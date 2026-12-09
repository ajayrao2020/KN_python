#A function in Python is a reusable block of code that performs a specific task.
# function exe when it is called
''''
syntax
def function_name():
'''
def print_add(a,b):
    print("Function start")
    print("Adition of 2 Values  is : ", a+b)
    print("Add and Print is done")
    return(a+b)
print_add(20,50)

value=print_add(20,30)
print(value)


# explain  for the return
def add1(): 
    return "Hello Ajay" 

'''
if you exec the above two line ... it will not display anything
when it is store in the variable than when you print it gives the value
which we can see in the 2 below lines .
'''
value = add1()
print(value)


# example 
def add2(a,b):  # a ,b are parameter.....
# parameter  -placefolder defined in function delcaration
    return a+b
total = (add2(1,2) * add2(3,4)) # actual values asked a, b is argument
print(total) # total = 3 * 7

#define and call a  functions
# Basic syntax
'''
def function_name(parameters):
    #function body
    return result

Part	                        Meaning
def                         	Keyword used to define a function
function_name               	Name you choose for the function
parameters	                    Names that receive input values; optional
:	                            Starts the function body
Indented statements	            Code belonging to the function
return	                        Sends a value back to the caller; optional
''' 

#A function without input
def say_hello():
    print("Hello!")
    print("You are learning Python.")


say_hello()

'''
Step by step:
1. Python executes def and creates the function.
2. The statements inside the function do not run yet.
3. say_hello() calls the function.
4. Python executes its body.
5. When the function finishes, execution continues after the call.
'''

#Parameters and arguments
def greet(name):
    print(f"Hello, {name}!")


greet("Ajay") #Hello, Ajay!

'''
Here:
- name is a parameter: the variable in the function definition.
- "Ajay" is an argument: the actual value supplied when calling it.
Think of a parameter as an empty labelled box. 
An argument is the value placed in that box for a particular call.
'''
#Multiple Parameters

def introduce(name, age):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")

introduce("Ajay", 36)

'''
output
My name is Ajay.
I am 36 years old.
'''

#Return a result from a function
def add(a, b):
    return a + b

answer = add(10, 5)
print(answer) # output 15

#A function that prints
def add_and_print(a, b):
    print(a + b)
answer = add_and_print(10, 5)
print("Stored value:", answer)

'''
15
Stored value: None

The function displays 15, but it does not explicitly return a result. 
Python therefore returns None, which represents the absence of a value.
'''

#A function that returns
def add_and_return(a, b):
    return a + b

answer = add_and_return(10, 5)

print("Stored value:", answer)

'''
Stored value: 15
'''
#return stops the function immediately
def check_number(number):
    if number < 0:
        return "Negative number"

    return "Zero or positive number"


print(check_number(-5))    # Negative number
print(check_number(10)) # Zero or positve number 

# Positional Arguments 
# value are matched according to their positions 
def subtract(a, b):
    return a - b


print(subtract(10, 3)) #  7 
print(subtract(3, 10)) # -7


#keyword arguments  you specify the parameter names explicitly

def introduce(name, city):
    print(f"{name} lives in {city}.")

introduce(name="Ajay", city="Mumbai")
introduce(city="Mumbai", name="Ajay")

'''
output 
Ajay lives in Mumbai.
Ajay lives in Mumbai.
'''

# mixing positional and keyword argument
introduce("Ajay", city="Mumbai") 
#For ordinary calls like this, positional arguments come before keyword arguments.
#Default parameter values
def greet(name, message="Welcome to Python"):
    print(f"Hello, {name}! {message}.")

greet("Ajay")
greet("Sanjay", "Good morning")

#Return multiple values
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

sum_result, difference, product = calculate(10, 5)
print("Addition:", sum_result)
print("Subtraction:", difference)
print("Multiplication:", product)

'''
Addition: 15
Subtraction: 5
Multiplication: 50
'''

#Variable scope: where a variable can be used
'''
Local variables
A variable created inside a function is usually local to that function.
'''
def show_total():
    total = 100
    print(total)

show_total() # 100

#Variable outside functions 
tax_rate = 0.10

def calculate_tax(amount):
    return amount * tax_rate
print(calculate_tax(200)) #output 20.0
#However, passing values explicitly often makes functions easier to understand:
def calculate_tax(amount, tax_rate):
    return amount * tax_rate

print(calculate_tax(200, 0.10))
#Assignment inside a function normally creates a local variable
number = 10

def change_number():
    number = 20
    print("Inside:", number)  #20

change_number()
print("Outside:", number)     #10

# Functions and lists: changing an object versus reassigning a name
#A function can modify a list passed to it:
def add_item(items):
    items.append("Python")

subjects = ["Math", "English"]
add_item(subjects)
print(subjects)   #['Math', 'English', 'Python']

# *args: accept a variable number of positional arguments
def add_numbers(*numbers):
    total = 0

    for number in numbers:
        total += number

    return total

print(add_numbers(10, 20))
print(add_numbers(10, 20, 30, 40))
print(add_numbers())

'''
30
100
0
The * collects extra positional arguments into a tuple.
'''

# **kwargs: accept a variable number of keyword arguments

#The ** collects extra keyword arguments into a dictionary.

def show_details(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

show_details(name="Ajay", course="Python", level="Beginner")

'''
name: Ajay
course: Python
level: Beginner
'''

'''
Feature	        Collects	                    Stored as
*args	        Extra positional arguments	    Tuple
**kwargs	    Extra keyword arguments	        Dictionary
'''

#Unpacking arguments when calling a function
def add(a, b):
    return a + b

numbers = [10, 5]
print(add(*numbers))
values = {"a": 20, "b": 3}
print(add(**values))

'''
15
23
'''

#Avoid mutable default arguments
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("Apple"))
print(add_item("Banana"))

'''
['Apple']
['Apple', 'Banana']
Default values are evaluated when the function is defined,
 rather than being recreated for every call.
 Both calls use the same default list.
'''

# Docstrings and type hints
def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b

'''
Part                            	Meaning
a: float	                        Indicates the expected type of a
b: float	                        Indicates the expected type of b
-> float	                        Indicates the expected return type
Triple-quoted string	            Docstring describing the function

You can view the documentation with:
'''
help(add)

#Practical example: your calculator using functions
def get_number(prompt):
    """Ask repeatedly until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate(first, second, choice):
    """Return the result of the selected operation."""
    if choice == "1":
        return first + second
    elif choice == "2":
        return first * second
    elif choice == "3":
        return first - second
    elif choice == "4":
        if second == 0:
            raise ValueError("Cannot divide by zero.")

        return first / second

    raise ValueError("Invalid operation.")


def main():
    while True:
        first = get_number("\nEnter the first number: ")

        print("\nChoose an operation:")
        print("1. Add")
        print("2. Multiply")
        print("3. Subtract")
        print("4. Divide")

        choice = input("Enter your choice (1–4): ").strip()

        while choice not in ("1", "2", "3", "4"):
            choice = input("Please enter 1, 2, 3, or 4: ").strip()

        second = get_number("Enter the second number: ")

        while choice == "4" and second == 0:
            print("Cannot divide by zero.")
            second = get_number("Enter a non-zero second number: ")

        result = calculate(first, second, choice)
        print(f"Result: {result:g}")

        again = input("Continue? (yes/no): ").strip().lower()

        while again not in ("yes", "y", "no", "n"):
            again = input("Please enter yes or no: ").strip().lower()

        if again in ("no", "n"):
            print("Goodbye!")
            break


main()

'''
Call	                    What it does	                        Returned value
get_number(...)	            Reads and converts the first number	    10.0
get_number(...) 	        Reads and converts the second number	5.0
calculate(10.0, 5.0, "1")	Adds the two numbers	                15.0
main()	                    Displays the result 
                            and controls repetition                 None when finished
'''

#return, break, and continue
'''
Statement.             Effect
return	               Exits the entire current function call
break	               Exits the nearest enclosing loop
continue	           Starts the next iteration of the nearest enclosing loop
'''
