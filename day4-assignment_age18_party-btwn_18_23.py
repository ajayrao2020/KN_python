# if the Age is 18 or more and than time is 18:00  and between 23:00 
from datetime import datetime  # to get the system date and time

age = int(input("Enter your age: "))
current_time = datetime.now().time() # this will give the current time
print(current_time)
print("______"*10)
result = age >= 18 and 18 <= current_time.hour and (
  current_time.hour < 23
   or current_time.hour == 23 and current_time.minute == 0
   and current_time.second == 0 and current_time.microsecond == 0
)

print(result) # this will give  result "True" or "False"

# To display the date  in the format HH:MM
from datetime import datetime

current_time = datetime.now().strftime("%H:%M")
print ("****"*10)
print("This will Display Current Time :" , current_time)  # Example: 18:30
print ("****"*10)
# to display the date in the format HH
current_hour = datetime.now().hour
print ("****"*10)
print("This will display current hours :" , current_hour)  # Example: 18
print ("****"*10)

