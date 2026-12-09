#example 1
a = 1
def dummy_func():
    a=0
    a+=2
    print("first ", a) # 2 local variable 
print("second ", a) # 1   #once function end variable is erased.

dummy_func()
print("third" ,a) # 1 global variable 

print("*"* 10)
# example 2 using global varaible in function which outside
a = 1
def dummy_func():
    global a
    a+=2
    print("first ", a) # 3 local variable 
print("second ", a) # 1   Global once function end variable inside is erased.

dummy_func()
print("third" ,a) # 3 global variable
print("*"* 10)

print("#"* 10)
#example 3
a = []
def dummy_func():
    a.append(123)
    print("local" , a) # [123]
print("Global", a)   # []
dummy_func()
dummy_func()
print("functon runs ", a)
print("@"*10)
#example 4
a = []
def dummy_func():
    a = []
    a.append(123)
    print("local" , a) # [123]
print("Global", a)   # []
dummy_func()
dummy_func()
print("functon runs ", a) # [] a new list object is created on each call. .

#example 5
# string is immutable ....
import os

text = "Hello"

def greet(text):
    print("Inside before:", os.getpid(), id(text), text)

    text += " Ajay"

    print("Inside after: ", os.getpid(), id(text), text)

print("Outside before:", os.getpid(), id(text), text)
greet(text)
print("Outside after: ", os.getpid(), id(text), text)
'''
output 
Outside before: 2333 4376536832 Hello
Inside before: 2333 4376536832 Hello
Inside after:  2333 4376572080 Hello Ajay
Outside after:  2333 4376536832 Hello

Same process ID on every line. Calling greet() runs the function in the same Python process.
Same object ID at first. The global text and the local parameter text initially
 refer to the same "Hello" string.
Different object ID after +=. Strings are immutable, 
so Python binds the local text to the result "Hello Ajay".
Same original object ID outside. The global text still refers to "Hello"
'''

#Example 6