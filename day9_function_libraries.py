#Default Argument 
def add(a=0): #default argument
    print(a) #will dsiplay default value  0
    print(a+10)
add(100)

#------
def enroll_class(class_name="classA"):
    print("Student enrolled to class", class_name)
enroll_class() # default classA..
enroll_class("ClassB") # will be display classB

# multiple argument
def add(a=0 , b=0, c=0):
    print( a+b)  
add(10,10) # it doesnt matter you are using all the argument .

# placing of the default argument so you cannot reverse add(a=10,b)
def add(a,b=0):
    print(a+b)
add(20) # this value will be for variable b 

# Arbitory Argument
'''
In Python, arbitrary arguments let a function accept a variable number 
of arguments. Use *args to collect extra positional arguments
 and **kwargs to collect extra keyword arguments.
 Syntax 	        Collects	                                Type inside the function
*args	    Extra values passed by position, like 10, 20, 30	Tuple
**kwargs	Extra values passed by name, like course="Python"	Dictionary
'''
# *args collects values into a tuple
def add(*value):
     for  i in value:
         print(i)
add(1,2,3)

#. **kwargs collects named values into a dictionary

def show_details(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

show_details(name="Ajay", course="Python", marks=85)

'''
name: Ajay
course: Python
marks: 85
'''
# positional argument 
def add_v3(a,b,*value):
    print(f"a value:{a}") # a value 1
    print(f"b value : {b}") # b value  2 
    print(f"value: , {value}") # value: , (3, 4, 5, 6, 7, 8, 9
add_v3(1,2,3,4,5,6,7,8,9)

#positional argument not in sequence
#key word argument key=value
def add_v4(a,b,c):
    print(a,b,c) # 10  11 12
add_v4(c=12,a=10,b=11)
print("**"*10)
#
def add_v5(a,b, *values,c):
    print(a)      # 1
    print(b)      #2 
    print(values) #[3,4,5]
    print(c)      #66
add_v5(1,2,3,4,5,c=66)


#example 
def add_v5(a,b,*values, **newvalues):
    print(a) #1
    print(b) #2
    print(values) #(3,4,5,6,7,8)
    print(newvalues) #{'c': 2, 'batch': 'ultimate data science 3.0'}
add_v5(1,2,3,4,5,6,7,8,c=2,batch="ultimate data science 3.0")

# you can not have a positional after the keyword 
#add_v5(1,2,3,4,5,6,7,8,c=2,batch="ultimate data science 3.0", 9) 9 will give error


'''
by default when you use the print statement you have space as field separator
if i use sep="," at the end   comma will be the field separator
\n will give a new print
'''
print("123","hello",123) #123 hello 123
print("123","hello",123,sep=",") # 123,hello,123

print("hello", end='\n')
print("world")
'''
output 
hello
world
'''

# example as calculator
def calc(a,b,**action_todo):
    answer = {}
    check_action = list(action_todo.keys())
    if 'add' in check_action:
        answer['add'] = a+b
    if 'sub' in check_action:
        answer['sub'] = a - b
    if 'mul' in check_action:
        answer['mult'] = a * b
    if 'div' in check_action:
        answer['div'] = a / b
    print(answer)
calc(10,20 ,mul=True,add=True) #{'add': 30, 'mult': 200}
calc(10,20 ,sub=True,div=True) #{'sub': -10, 'div': 0.5}

#pip ---- app installer
#  OS library 