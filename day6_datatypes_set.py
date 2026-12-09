#  A set in Python stores a collection of unique items. It is useful when you want to remove duplicates, check membership, or compare groups of values.

numbers = {10, 20, 20, 30}
print(numbers)  # Contains 10, 20, and 30
# the duplicate 20 is stored only once .The display order of a set is not guaranted.

'''
1. Main properties
Property	            Meaning
-------------------------------------------------------
Unique items	        Duplicate values are removed
Unordered	            Items have no guaranteed position
No indexing or slicing	You cannot use items[0] or items[1:3]
Mutable	                You can add and remove items
Hashable elements only	Strings, numbers, and suitable tuples are allowed; lists and dictionaries are not
'''

fruits = {"apple", "banana", "mango"}
print("apple" in fruits) # True
# print(fruits[0])  # TypeError: 'set' object is not subscriptable

#Creating a set  Use curly brackets containing values:
fruits = {"apple", "banana", "mango"}

# use set() with an iterable

numbers = set([10, 20, 20, 30])
print(len(numbers))  # 3

# A string produces a set of its unique characters:
letters = set("banana")
print(letters) # Contains 'b', 'a', and 'n'

# create an empty set with set () 
empty_set = set()
empty_dictionary = {}

print(type(empty_set))         # <class 'set'>
print(type(empty_dictionary))  # <class 'dict'>

# adding items add() and update () 
# add ()  add one items 
fruits = {"apple", "banana"}
fruits.add("mango")
fruits.add("apple")  # Already present, so nothing changes
print(len(fruits))   # 3

# update() adds each item from an iterable:

numbers = {10, 20}
numbers.update([20, 30, 40])
print(numbers == {10, 20, 30, 40}) # True

# The difference is important when using strings:
first = set()
first.add("cat")

print(first)
# {'cat'}

second = set()
second.update("cat")

print(second == {"c", "a", "t"})  # True

# add("cat") adds one complete string. update("cat") adds its individual characters.

# Removing items
'''
Method	            Behavior
remove(value)	    Removes the value; raises KeyError if missing
discard(value)  	Removes the value if present; no error if missing
pop()	            Removes and returns an arbitrary item
clear()	            Removes all items
'''
# example using remove() : 
fruits = {"apple", "banana", "mango"}
fruits.remove("banana")
print("banana" in fruits) # False
# fruits.remove("orange") # KeyError: 'orange'

#Use discard() if the item might be absent:
fruits.discard("orange")  # No error

# pop() does not remove a predictable first or last item:
numbers = {10, 20, 30}
removed = numbers.pop()
print(removed)       # One of the items
print(len(numbers))  # 2

# to empty a set 
numbers.clear()
print(numbers) # set()

# Checking membership

# use in and not in: 

courses = {"Python", "AWS", "Linux"}
print("Python" in courses)      # True
print("Java" not in courses)    # True
print("python" in courses)      # False

# Looping through a set
fruits = {"apple", "banana", "mango"}
for fruit in fruits:
    print(fruit)

# For sorted output, use sorted():
for fruit in sorted(fruits):
    print(fruit)

'''
output 
 apple
banana
mango
'''
# sorted() returns a new list. It does not turn the set into an ordered collection.
print(sorted(fruits)) # ['apple', 'banana', 'mango']

# Set operations: comparing groups
# Suppose these are students enrolled in two courses:
python_students = {"Ajay", "Ravi", "Priya"}
aws_students = {"Ajay", "Neha", "Priya"}

'''
Operation	                Meaning	                                    Operator
Union	                Everyone in either group	                     a | b
Intersection	        People in both groups	                         a & b
Difference	            People in the first group but not the second	a - b
Symmetric difference	People in exactly one group                 	a ^ b
'''

# Union — combine both groups
all_students = python_students | aws_students
print(sorted(all_students)) # ['Ajay', 'Neha', 'Priya', 'Ravi']

# Equivalent method:
all_students = python_students.union(aws_students)

# Intersection — find common items
both_courses = python_students.intersection(aws_students)

# Difference — find items in one group only
python_only = python_students - aws_students
print(sorted(python_only)) # ['Ravi']

# Symmetric difference — items in exactly one group

one_course_only = python_students ^ aws_students
print(sorted(one_course_only)) # ['Neha', 'Ravi']
# These operations create new sets. The original sets remain unchanged.

'''
Use these when you want to modify the original set:
Method	                Operator equivalent                     	Result
a.update(b)	                        a |= b	                        Keep everything from either set
a.intersection_update(b)	        a &= b	                        Keep only common items
a.difference_update(b)	            a -= b	                       Remove items found in b
a.symmetric_difference_update(b)	a ^= b	                        Keep items in exactly one set
'''

#example 
numbers = {10, 20, 30}
numbers.intersection_update({20, 30, 40})
print(sorted(numbers))   # [20, 30]

# subsets, supersets and disjoint sets 
required_skills = {"Python", "AWS"}
my_skills = {"Python", "AWS", "Linux"}

print(required_skills.issubset(my_skills)) # True

# A superset contains every item from another set:
print(my_skills.issuperset(required_skills))# True


# Disjoint sets have no common items:
first = {1, 2}
second = {3, 4}
print(first.isdisjoint(second))# True

'''
Useful comparison operators:
Expression	            Meaning
a <= b	            a is a subset of b, including equality
a < b	            a is a proper subset: a subset but not equal
a >= b	            a is a superset of b, including equality
a > b	            a is a proper superset
a == b          	Both sets contain the same items
'''

#Set equality ignores order:
print({10, 20, 30} == {30, 10, 20})# True


#Removing duplicates from a list
names = ["Ajay", "Ravi", "Ajay", "Priya", "Ravi"]
unique_names = set(names)
print(sorted(unique_names))# ['Ajay', 'Priya', 'Ravi']


#This removes duplicates, but does not preserve the original list order.

#If you need to keep the first occurrence order for hashable items:
unique_names = list(dict.fromkeys(names))
print(unique_names)# ['Ajay', 'Ravi', 'Priya']


# What can a set contain?

#Set elements must be hashable. Common examples include numbers, strings, and tuples whose elements are also hashable.

items = {10, "Python", (1, 2)}
print((1, 2) in items)# True


#Lists, dictionaries, and ordinary sets cannot be elements:
# invalid = {[1, 2], [3, 4]}# TypeError: unhashable type: 'list'


#You cannot change part of an existing set element through the set. To replace a value, remove the old value and add the new one:
names = {"Ajay", "Ravi"}
names.remove("Ravi")
names.add("Rahul")
print(sorted(names))# ['Ajay', 'Rahul']


#An advanced detail: values that compare equal are treated as duplicates.
values = {1, True, 1.0}
print(len(values))# 1
#This happens because 1, True, and 1.0 compare equal and have matching hashes.
# Assignment versus copying

#Assignment gives another name to the same set:
original = {10, 20}
another = original
another.add(30)
print(original == {10, 20, 30}) # Trueprint(original is another)# True


#Use copy() to create a separate set:
original = {10, 20}
another = original.copy()
another.add(30)
print(sorted(original))  # [10, 20]print(sorted(another))   # [10, 20, 30]


#Set comprehensions

#A set comprehension creates a set using an expression and a loop:

numbers = [1, 2, 2, 3, 4]
squares = {number ** 2 for number in numbers}
print(sorted(squares))# [1, 4, 9, 16]


#Duplicate results are stored only once.

#You can include a condition:
even_numbers = {   
     number    
     for number in range(1, 11) 
     if number % 2 == 0}
print(sorted(even_numbers))# [2, 4, 6, 8, 10]


#Compare the syntax:
[number ** 2 for number in range(3)]          # List
{number ** 2 for number in range(3)}          # Set
{number: number ** 2 for number in range(3)}  # Dictionary


#The dictionary comprehension contains a colon separating key and value.

#. frozenset: an immutable set

#A frozenset supports membership checks and set comparisons, but you cannot add or remove items.
permissions = frozenset(["read", "write"])
print("read" in permissions)# True
# permissions.add("delete")# AttributeError


#Because a frozenset is hashable, it can be an element of another set:
groups = {    frozenset({"Ajay", "Ravi"}), 
             frozenset({"Priya", "Neha"})}
print(len(groups))       # 2


#Practical example: checking attendance
registered_students = {"Ajay", "Ravi", "Priya", "Neha"}
present_students = {"Ajay", "Priya", "Karan"}
# Registered students who attended
attended = registered_students & present_students
# Registered students who did not attend
absent = registered_students - present_students
# Present people who were not registered
unregistered = present_students - registered_students
print(f"Attended: {sorted(attended)}")
print(f"Absent: {sorted(absent)}")
print(f"Unregistered: {sorted(unregistered)}")

'''
Output:
Attended: ['Ajay', 'Priya']
Absent: ['Neha', 'Ravi']
Unregistered: ['Karan']

Sets make these comparisons easy because each operation directly expresses a relationship between groups.
'''
#Practice

#Start with:
first = {10, 20, 30, 40}
second = {30, 40, 50, 60}

'''
Try to:
1. Add 70 to first.
2. Remove 20 from first.
3. Find the values common to both sets.
4. Find all unique values across both sets.
5. Find values in first but not in second.
6. Check whether {30, 40} is a subset of second.
'''

first = {10, 20, 30, 40}
second = {30, 40, 50, 60}

# 1. Add an item
first.add(70)
print("After adding 70:", sorted(first))

# 2. Remove an item
first.remove(20)
print("After removing 20:", sorted(first))

# 3. Common values
print("Common values:", sorted(first & second))

# 4. All unique values
print("All unique values:", sorted(first | second))


'''
output 
After adding 70: [10, 20, 30, 40, 70]
After removing 20: [10, 30, 40, 70]
Common values: [30, 40]
All unique values: [10, 30, 40, 50, 60, 70]
Only in first: [10, 70]
Is {30, 40} a subset? True

'''
