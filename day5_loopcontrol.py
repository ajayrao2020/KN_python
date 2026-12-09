'''
In Python, loop control lets you decide what happens during a for or while loop. 
For example, you can stop searching when you find an item 
or skip an invalid entry and keep processing the rest.

Statem      What it does	                                    Example use
break	  Exits the loop immediately	                        Stop when you find the item you’re looking for
continue  Skips the rest of the current iteration     	        Skip an invalid entry and move to the next one
pass	  Does nothing, so execution moves to the next line	    Leave a placeholder for code you’ll write later
'''

#break -stop the loop 
for number in range(1, 6):
    if number == 3:
        break

    print(number)

print("Loop finished")

'''
output 
1
2
Loop finished

The loop prints 1 and 2. When number becomes 3, 
Python reaches break, exits the loop, and runs print("Loop finished"). 
The print(number) line sits after break, so 3 is never printed.
'''
#continue -skip on iteration
for number in range(1, 6):
    if number == 3:
        continue

    print(number)
'''
output 
1
2
4
5

When number is 3, 
continue skips print(number) for that iteration. The loop picks up with 4.

'''
# example of continue 
for i  in range(1,11):
    if i ==5:
        continue
    else:
        print("inside the loop",i)
    print("outside the loop", i)

# it will skip 5 both in inside the loop and outside the loop
#pass -leave a placeholder 
for number in range(1, 6):
    if number == 3:
        pass  # Add special handling for 3 later

    print(number)

'''
output
1
2
3
4
5
pass means "do nothing here" Python sees it and moves to the next line.
When number is 3, Python executes pass and 
then reaches print(number). That’s why 3 appears in the output here.
'''
#pass example 
for i  in range(1,11):
    if i ==5:
        pass
    else:
        print("inside the loop",i)
    print("outside the loop", i)
# it will be print 5 only for the outside loop not for the inside loop

print("="*10)
#Using break and continue together in a while loop
#This example accepts numbers until the user enters 0. It skips negative numbers.
while True:
    number = int(input("Enter a number (0 to quit): "))

    if number == 0:
        break

    if number < 0:
        print("Skipping negative number")
        continue

    print("Square =", number ** 2)

print("Program finished")

'''
Input	 What happens
4	    Prints Square = 16, then asks for another number
-2	    Prints Skipping negative number and goes straight back to input()
0	    Exits the loop and prints Program finished
'''
