#control Flow 
#Control flow means the order in which Python runs your code.
#It lets a program make decisions, repeat actions, and stop or skip parts of a loop.
#Sequential flow: run code in order
#Normally, Python runs statements from top to bottom.
print("Start")
age = 20
print(age)
print("End")
print("**"*10)
#Conditional flow: make decisions
#Use if, elif, and else to choose which code runs.
#if: run code when a condition is true
age = 20

if age >= 18:
    print("You are eligible.")
print("***"*10)

#if...else: choose between two options
age = 16

if age >= 18:
    print("You are an adult.")
else:
    print("You are under 18.")

print("***"*10)

#if...elif...else: check multiple conditions
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

print("**"*10)

# Example with  your age from the system-time 
#Access is allowed when both conditions are true:
#- Age is at least 18.
#- The computer’s local time is between 18:00 and exactly 23:00, including the endpoints.
from datetime import datetime, time

age = int(input("Enter your age: "))
current_time = datetime.now().time()

if age >= 18 and time(18, 0) <= current_time <= time(23, 0):
    print("Access allowed.")
else:
    print("Access denied.")

print("**"*10)

#Loop : repeat code 
#for : repeat for each item 
for fruit in ["apple", "banana", "mango"]:
    print(fruit)

print("**"*10)
  
# while : repeat whiule a condition is true 
count = 1

while count <= 3:
    print(count)
    count += 1

print("**"*10)

# Statement the Change Loop Executions

#break: Stop the loop immediately
for number in range(1, 6):
    if number == 3:
        break
    print(number)
print("**"*10)


#continue: skip the current iteration
for number in range(1, 6):
    if number == 3:
        continue
    print(number)

print("**"*10)

#pass: do nothing
#Use pass as a placeholder when Python requires a statement.
age = 20

if age >= 18:
    pass  # Add code here later

print("Program continues.")

print("**"*10)

#return: leave a function
def check_age(age):
    if age >= 18:
        return "Adult"
    return "Under 18"

print(check_age(20))
print(check_age(16))

print("**"*10)

