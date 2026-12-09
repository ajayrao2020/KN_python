
#Scope of a variable in Python
'''
Scope means where in your code Python 
can find a variable by its name. For example,
a variable created inside a function is usually 
available only inside that function.
'''
#Local and global scope
name = "Ajay"  # Global variable

def greet():
    message = f"Hello, {name}"  # Local variable
    print(message)

greet()         # Hello, Ajay
print(name)     # Ajay
#print(message)  # NameError

#The assignment inside play() creates a local score. Inside the function, 
#that local name takes priority over the global score. This is called shadowing.

score = 100

def play():
    score = 20
    print("Inside:", score)

play()
print("Outside:", score)


#The LEGB rule
'''
When Python looks up a name inside a function, it generally searches in this order.
Order       	Scope	        Where Python looks
----------------------------------------------------
L	            Local	          Inside the current function
E	            Enclosing	      Inside any outer function, starting with the nearest one
G	            Global	          At the top level of the current file or module
B	            Built-in	      Python’s predefined names, such as print, len, and int

Python stops when it finds a match. If it finds no match, it raises NameError.
'''
#Enclosing scope example
def outer():
    course = "Python"

    def inner():
        print(course)

    inner()

outer()  # Python
'''
inner() has no local variable called course,
 so it finds course in the enclosing function, outer().
'''

#Reading and updating a variable from another scope
'''
A function can read an outer variable directly. 
To assign a new value to that name from inside the function, 
use global or nonlocal, depending on where the variable lives.
'''

'''
Keyword	                    Which variable it lets you reassign
----------------------------------------------------------------------
global	                    A variable at the top level of the module
nonlocal	                An existing variable in an enclosing function
'''
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)  # 2

'''
If you remove global count, count += 1 raises UnboundLocalError.
The assignment makes Python treat count as local throughout increment(),
but += tries to read that local variable before it has a value.
'''
#Scope inside if, for, and try
'''
if, for, and try blocks do not create a new scope in Python.
 A name assigned inside one of these blocks belongs
to the surrounding scope, provided Python actually runs the assignment.
This matters for the exception-handling example from before.
'''
try:
    number = int("25")
except ValueError:
    print("Invalid number.")
else:
    print(number)  # 25

'''
number is visible in else because the try block shares the surrounding scope.
 If you change "25" to "abc", the conversion fails before number gets a value.
 Python runs except and skips else.
 Scope tells you where a name is visible. 
 Execution tells you whether it has been assigned yet.
'''

