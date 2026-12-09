#Data Types Non-primitive Data-type
#string operations 
#In Python, non-primitive data types usually means types that hold collections of values, such as lists, tuples, sets, and dictionaries.


# list A list in Python stores multiple values in one variable. You can add, remove, change, sort, and access its items.
# Main properties of a list
'''
Property	             Meaning
Ordered	                Items have positions, and their order is preserved
Mutable	                You can change the list after creating it
Allows duplicates	    The same value can appear multiple times
Allows mixed types	    Items can be strings, numbers, Boolean values, or other objects
Dynamic size	        You can add and remove items
'''
letters = list("Python")
print(letters) # ['P', 'y', 't', 'h', 'o', 'n']

numbers = list(range(1, 6))
print(numbers) # [1, 2, 3, 4, 5]

fruits = ["apple", "banana", "mango", "orange"]
'''
Item	Positive index	Negative index
"apple"     0	             -4
"banana"	1	             -3
"mango"	    2	             -2
"orange"	3           	 -1
'''
print(fruits[0])   # apple
print(fruits[2])   # mango

print(fruits[-1])  # orange — last item
print(fruits[-2])  # mango — second-last item

#Use len() to find the number of items:
print(len(fruits)) # 4

#Slicing: getting part of a list.  
#syntax  list_name[start:stop:step]
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[1:4])   # [20, 30, 40]
print(numbers[:3])    # [10, 20, 30]
print(numbers[3:])    # [40, 50, 60]
print(numbers[::2])   # [10, 30, 50]
print(numbers[::-1])  # [60, 50, 40, 30, 20, 10]

#Adding items: append(), extend(), and insert()

'''
Method	                    Purpose
append(item)	            Adds one item at the end
extend(iterable)	        Adds each item from an iterable at the end
insert(index, item)	        Adds one item at a chosen position
'''

#append example

fruits = ["apple", "banana"]
fruits.append("mango")
print(fruits)              # ['apple', 'banana', 'mango']

#If you append a list, that entire list becomes one nested item:

numbers = [10, 20]
numbers.append([30, 40])
print(numbers) # [10, 20, [30, 40]]
print(len(numbers)) # 3

#extend() adds individual items:

numbers = [10, 20]
numbers.extend([30, 40])
print(numbers)  # [10, 20, 30, 40]

#A string is iterable, so extending with a string adds its characters:
letters = ["A"]
letters.extend("BC")
print(letters)  # ['A', 'B', 'C']

#insert() adds at a position:

fruits = ["apple", "mango"]
fruits.insert(1, "banana")
print(fruits) # ['apple', 'banana', 'mango']

#Removing items

'''
Operation	            What it removes             	            Returns removed item?
remove(value)	         First matching value	                         No
pop(index)	            Item at an index; last item by default	         Yes
del items[index]	    Item at an index            	                 No
del items[start:stop]	A slice of items	                             No
clear()             	All items	                                     No
'''

#remove() removes by value:

numbers = [10, 20, 30, 20]
numbers.remove(20)
print(numbers)  # [10, 30, 20]

#pop() removes by position and returns the item:

fruits = ["apple", "banana", "mango"]
removed_fruit = fruits.pop(1)
print(removed_fruit)  # banana
print(fruits)        # ['apple', 'mango']

#Without an index, it removes the last item:
last_fruit = fruits.pop()
print(last_fruit)  # mango
print(fruits)     # ['apple']

#del can remove a slice:

numbers = [10, 20, 30, 40, 50]
del numbers[1:4]
print(numbers) # [10, 50]

#clear() empties the list:

numbers = [10, 20, 30]
numbers.clear()
print(numbers)    # []

#Searching for items. Use in or not in to check membership:
fruits = ["apple", "banana", "mango"]
print("banana" in fruits)      # True
print("orange" not in fruits)  # True

#String comparisons are case-sensitive:
print("Apple" in fruits)  # False


#Use index() to find the first matching position:
numbers = [10, 20, 30, 20]
print(numbers.index(20))   # 1

#If the item is missing, index() raises ValueError. You can check first:
fruits = ["apple", "banana", "mango"]
search_item = "orange"
if search_item in fruits:
    print(fruits.index(search_item))
else:
    print("Item not found")  # Item not found

#Use count() to count occurrences:
numbers = [10, 20, 20, 30, 20]
print(numbers.count(20))  # 3
print(numbers.count(99))  # 0

#Looping through a list

fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)
#Output
#apple
#banana
#mango

#Read both the position and value with enumerate():
fruits = ["apple", "banana", "mango"]
for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")

'''
output 
Index 0: apple
Index 1: banana
Index 2: mango
'''

#For display numbering starting at 1:

for number, fruit in enumerate(fruits, start=1):
    print(f"{number}. {fruit}")

'''
1. apple
2. banana
3. mango

start=1 changes the displayed counter; the list’s actual indexes still start at 0.
'''

#Sorting and reversing

#sort() changes the original list:
numbers = [40, 10, 30, 20]
numbers.sort()
print(numbers) # [10, 20, 30, 40]

#Descending order:
numbers = [40, 10, 30, 20]
numbers.sort(reverse=True)
print(numbers)
# [40, 30, 20, 10]

#sorted() returns a new list:
numbers = [40, 10, 30, 20]
sorted_numbers = sorted(numbers)
print(sorted_numbers)  # [10, 20, 30, 40]
print(numbers)         # [40, 10, 30, 20]

#You can choose how to sort using key:

words = ["banana", "fig", "apple"]
words.sort(key=len)
print(words)     # ['fig', 'apple', 'banana'] Here, Python sorts by each word’s length.

#reverse() reverses the current order:

numbers = [30, 10, 20]
numbers.reverse()
print(numbers)  # [20, 10, 30]

#Common mistake: Assigning the result of sort():

numbers = [30, 10, 20]
result = numbers.sort()
print(numbers)  # [10, 20, 30]
print(result)   # None

#Assignment versus copying

original = [10, 20, 30]
another = original
another.append(40)
print(original)  # [10, 20, 30, 40]
print(another)   # [10, 20, 30, 40]
print(original is another)  # True

#Use copy() to create a separate outer list:

original = [10, 20, 30]
another = original.copy()
another.append(40)
print(original)  # [10, 20, 30]
print(another)   # [10, 20, 30, 40]
print(original is another)  # False

#Other ways to make a shallow copy are:
another = original[:]
another = list(original)

#Nested lists need extra care:

original = [[1, 2], [3, 4]]
another = original.copy()
another[0][0] = 99
print(original)  # [[99, 2], [3, 4]]. A shallow copy creates a new outer list, but its inner lists are shared

#For independent nested lists, use deepcopy():

import copy
original = [[1, 2], [3, 4]]
another = copy.deepcopy(original)
another[0][0] = 99
print(original)  # [[1, 2], [3, 4]]
print(another)   # [[99, 2], [3, 4]]

#Nested lists A list can contain other lists.
students = [
    ["Ajay", 85],
    ["Ravi", 90],
    ["Priya", 95]
]
#Access a whole inner list:
print(students[0])  # ['Ajay', 85]

#Access a value inside it:

print(students[0][0])  # Ajay
print(students[0][1])  # 85

'''
students[0][1] means:
1. Select the first inner list: ["Ajay", 85].
2. Select its item at index 1: 85.
'''
#Loop through the records:
for name, marks in students:
    print(f"{name} scored {marks}")

'''
Output
Ajay scored 85
Ravi scored 90
Priya scored 95
'''
#List comprehensions A list comprehension is a compact way to create a list.
squares = []
for number in range(1, 6):
    squares.append(number ** 2)
print(squares) # [1, 4, 9, 16, 25]
#The equivalent comprehension is:
squares = [number ** 2 for number in range(1, 6)]
print(squares) # [1, 4, 9, 16, 25]

#General pattern
#[expression for item in iterable]

#You can also filter items:
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [
    number for number in numbers
    if number % 2 == 0
]
print(even_numbers) # [2, 4, 6]

#number % 2 == 0 checks whether the number divides by 2 with no remainder.

#Joining and repeating lists
#Use + to create a combined list:
first = [10, 20]
second = [30, 40]
combined = first + second
print(combined) # [10, 20, 30, 40]

#Use * to repeat items:
zeros = [0] * 4
print(zeros)
# [0, 0, 0, 0]

#Be careful when repeating nested lists:
rows = [[0, 0]] * 3
rows[0][0] = 9
print(rows)
# [[9, 0], [9, 0], [9, 0]]

#All three items refer to the same inner list.
#Create separate inner lists with a comprehension:
rows = [[0, 0] for _ in range(3)]
rows[0][0] = 9
print(rows) # [[9, 0], [0, 0], [0, 0]]
#Here, _ is a variable name commonly used when the loop value is not needed.

#Useful functions with lists
marks = [75, 80, 95, 60, 90]

print(len(marks))  # 5 — number of items
print(sum(marks))  # 400 — total
print(min(marks))  # 60 — smallest
print(max(marks))  # 95 — largest

average = sum(marks) / len(marks)
print(average)     # 80.0

#The average calculation requires a nonempty list to avoid division by zero.

#Avoid removing items while looping over the same list
#Removing items shifts the remaining positions, which can cause the loop to skip items.
numbers = [2, 4, 6, 7]

for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)

print(numbers) # [4, 7]

#The value 4 was skipped after the earlier removal shifted its position.
#Build a filtered list instead:
numbers = [2, 4, 6, 7]
numbers = [
    number for number in numbers
    if number % 2 != 0
]
print(numbers) # [7]

#How list performance affects your choice

#Python list stores references to objects in a resizable array. This makes some operations faster than others.

'''
Operation	                        Typical time cost	  Practical meaning
Access by index: items[i]   	    O(1)	              Fast direct access
Append at the end	                O(1)                  amortized	Usually fast; occasional resizing
Pop from the end	                O(1)	              Fast removal
Search: value in items	            O(n)	              May check every item
Insert/remove near the beginning	O(n)	              Remaining items must shift
'''