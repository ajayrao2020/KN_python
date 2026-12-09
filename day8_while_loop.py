
#while loop repeateadly execute a block of code  until condition true ...


'''
# syntax while condition:     # Code to repeat
while starts the loop.
condition is checked before every repetition.
Indentation identifies the statements inside the loop.
Each repetition is called an iteration.
'''
#print numbers from 1 to 5
number = 1

while number <= 5:
    print(number)
    number += 1

print("Loop finished")

'''
Step-by-step explanation:
1. number = 1 sets the starting value.
2. Python checks whether number <= 5.
3. If the condition is True, Python prints the number.
4. number += 1 increases the number by 1.
5. Python returns to the condition and checks it again.
6. When number becomes 6, the condition is False, so the loop stops.
number += 1 means the same as number = number + 1.
'''
#Counting backwards Use subtraction to reduce the value each time.

count = 5

while count >= 1:
    print(count)
    count -= 1

print("Go!")

'''
output
5
4
3
2
1
Go!
'''
start = 0 
while (start < 10):
     print("Hello ", start)
     start+=1 #condtion to make False or stop 
print('while loop : end')

#Calulator  with caluting the numbers 
start = 0 
stop=True 
while stop:
    val = float(input("Enter value you want to add: "))
    start += val
    print(start)

    user_continue  = input("Do you want to continue  y for yes and n for No :  ").lower()
# till you press n it will go  on adding to the number.
    if user_continue == 'n':
        stop = False

'''
upgrade the above code and ask user : 
to input  a number ask user whay want to do with number ( 1 to add , 2 multiple 3 subtract , 4 divide)
user select 1  do addition
once done  , ask if they want to continue 
'''
while True:
    # Get the first number
    try:
        first_number = float(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    # Show the available operations
    print("\nWhat do you want to do?")
    print("1. Add")
    print("2. Multiply")
    print("3. Subtract")
    print("4. Divide")

    choice = input("Enter your choice (1–4): ").strip()

    # Keep asking until the choice is valid
    while choice not in ("1", "2", "3", "4"):
        choice = input("Invalid choice. Enter 1, 2, 3, or 4: ").strip()

    # Get the second number
    while True:
        try:
            second_number = float(input("Enter the second number: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == "4" and second_number == 0:
            print("Cannot divide by zero. Enter another number.")
            continue

        break

    # Perform the selected operation
    if choice == "1":
        result = first_number + second_number
        symbol = "+"
    elif choice == "2":
        result = first_number * second_number
        symbol = "*"
    elif choice == "3":
        result = first_number - second_number
        symbol = "-"
    else:
        result = first_number / second_number
        symbol = "/"

    print(f"\nResult: {first_number:g} {symbol} {second_number:g} = {result:g}")
#{second_number:g} #  uses general number formatting. For simple numbers, it removes unnecessary trailing decimal zeros:
    # Ask whether to perform another calculation
    again = input("\nDo you want to continue? (yes/no): ").strip().lower()

    while again not in ("yes", "y", "no", "n"):
        again = input("Please enter yes or no: ").strip().lower()

    if again in ("no", "n"):
        print("Thank you! Goodbye.")
        break

    print()
