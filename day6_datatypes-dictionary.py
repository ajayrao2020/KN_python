#A dictionary in Python stores information as key–value pairs.
student = {
    "name": "Ajay",
    "age": 36,
    "course": "Python"
}

'''
DIFFERENCE BETWEEN THE LIST AND DICTIONARY 
-----------------------------------------------
Feature	                List	                    Dictionary
------------------------------------------------------------------
Syntax	            [item1, item2]	                {"key": value}
Access items using	Index, such as 0, 1, 2	        Key, such as "name"
Best for	        A collection of items in order	Information with meaningful labels
Duplicates	        Allows duplicate items	        Keys must be unique; values can repeat
Can be changed? 	Yes	Yes
Order	Maintains   item order	                    Maintains insertion order
'''

#To find a value, you use its key.
print(student["name"]) # Ajay

#Dictionary syntax and properties
'''

dictionary_name = {
    key: value,
    key: value
}
'''

'''
- Curly brackets {} contain the dictionary.
- A colon : separates a key from its value.
- Commas separate the pairs.
A dictionary has these properties:
Property           	        Meaning
--------------------------------------------------------
 Mutable	                You can add, change, and remove entries
Unique keys     	        Each key appears only once
Repeated values allowed	    Different keys can have the same value
Insertion order preserved	Entries retain the order in which they were added
Accessed by key	            You retrieve values using keys rather than positions
'''
#Creating dictionaries

employee = {
    "name": "Ajay",
    "department": "IT",
    "salary": 50000
}
print(employee)

# Creating an empty dictionary 
employee = {}

# you can then add entires 
employee["name"] = "Ajay"
employee["department"] = "IT"

print(employee)      # {'name': 'Ajay', 'department': 'IT'}

# using dict() : 
student = dict(name="Ajay", age=54)
print(student)       # {'name': 'Ajay', 'age': 54}

# you can also build a dictionary from pairs: 

pairs = [ ("name", "Ajay "), ("age", 54)]
student = dict(pairs)
print(student)       #{'name': 'Ajay ', 'age': 54}

#Accessing values:brackets versus get()
student = { 
    "name": "Ajay" , 
    "age": 54
}
print(student["name"])  #Ajay
print(student["age"])   #54    
#if this key does not exist, Python raises KeyError:
#print(student["city"])  #keyError: 'city' as city is not there in the data

#get() handles a missing key without raising keyError:
print(student.get("name")) #Ajay
print(student.get("city")) #None.  
#you can provide a default value: 
print(student.get("city", "Not provided")) # Not provided

'''
Expression                      If the key exist    If the key is missing
student["city"]	                Returns its value	Raises KeyError
student.get("city")     	    Returns its value	Returns None
student.get("city", "Unknown")	Returns its value	Returns "Unknown"

Important: get() does not add the missing key to the dictionary.
'''
student = {"name": "Ajay"}

print(student.get("city", "Mumbai"))
print(student)

'''
output 
-------
Mumbai
{'name': 'Ajay'}
'''

#Adding and updating entries
#syntax.              dictionary[key] = value
#if the key is new, python adds an entry
#if the key exists , Python replace its value

student= { 
       "name": "Ajay", 
       "age": 36   
}

#add a new entry
student["city"] = "Mumbai"

#update an existing entry
student["age"] = 37
print(student)    #{'name': 'Ajay', 'age': 37, 'city': 'Mumbai'}

#updasting an existing value does not move its key to the ends
#update several entries with update() : 

student.update({
    "age": 38,
    "course": "AWS CloudOps"
})

print(student) # {'name': 'Ajay', 'age': 38, 'city': 'Mumbai', 'course': 'AWS CloudOps'}

#update() changes the orginal dictionary and returns None.


#Keys must be unique   if you repeat a key , the last value wins.

student = {
    "name": "Ajay",
    "age": 36,
    "age": 40        # so the age is added again so the last value will be added
}

print(student) # {'name': 'Ajay', 'age': 40}

#value can repeat:
marks = {
    "Ajay": 85,
    "Ravi": 85,
    "Priya": 95
}
print(marks) #'Ajay': 85, 'Ravi': 85, 'Priya': 95}
# Here, the keys are different, so both scores of 85 are stored.
#Strings keys are case-sensitive
details = {
    "name": "Ajay",
    "Name": "Ravi"
}

print(details["name"])  # Ajay
print(details["Name"])  # Ravi

'''
What can be a dictionary key?
A dictionary key must be hashable.
 This means it has a stable hash value and supports the equality rules needed for dictionary lookup.
Common valid keys include strings, integers, and tuples containing hashable items.
'''
example = {
    "name": "Ajay",
    100: "Employee number",
    (19, 72): "Location"
}

print(example[100])       # Employee number
print(example[(19, 72)])  # Location
print(example["name"]) # "Ajay"

#lists. dictionaries and sets cannot be keys:

#Values have fewer restrictions: they can be lists, dictionaries, numbers, strings, or other objects.
student = {
    "name": "Ajay",
    "marks": [80, 90, 85],
    "address": {
        "city": "Mumbai",
        "country": "India"
    }
}
print(student) #{'name': 'Ajay', 'marks': [80, 90, 85], 'address': {'city': 'Mumbai', 'country': 'India'}}
#Checking whether a key or value exists
student = {
    "name": "Ajay",
    "age": 36
}

print("name" in student)  # True
print("city" in student)  # False
print("Ajay" in student)  # False

#To check values, use .values():
print("Ajay" in student.values())  #True 

#To check a key-value pair , use .items():

print(("name", "Ajay")in student.items()) #True 
 #Reading  keys, values and pairs python provides three useful methods:
student = {
    "name": "Ajay",
    "age": 36,
    "course": "Python"
}
print(student.keys())
print(student.values())
print(student.items())

'''
output
dict_keys(['name', 'age', 'course'])
dict_values(['Ajay', 36, 'Python'])
dict_items([('name', 'Ajay'), ('age', 36), ('course', 'Python')])

Method	    Provides
keys()	    All keys
values()	All values
items()	    All key–value pairs as tuples
'''
#These return view objects, which reflect changes to the dictionary:
student = {"name": "Ajay"}
keys_view = student.keys()

student["age"] = 36

print(keys_view)
# dict_keys(['name', 'age'])
# use lists() when you want a separate list of the current keys:
keys_list = list(student.keys())

print(keys_list) # ['name', 'age']

#Looping through a dictionary  Loop through keys:

student = {
    "name": "Ajay",
    "age": 36,
    "course": "Python"
}

for key in student:
    print(key)

'''
name
age
course
'''
#Loop through values:
for value in student.values():
    print(value)

'''
Ajay
36
Python
'''
#Loop through keys and values together:
for key, value in student.items():
    print(f"{key}: {value}")

'''
name: Ajay
age: 36
course: Python
'''
#In this loop, each pair is unpacked into two variables:
key, value = ("name", "Ajay")

#Removing entries 
'''
Operation	        Purpose	                        Return value
----------------------------------------------------------------------------
pop(key)	        Removes a chosen key	        Removed value
popitem()	        Removes the last inserted pair	Removed (key, value) tuple
del dictionary[key]	Removes a chosen key	        No return value
clear()	            Removes all entries             None
'''

#pop () removes an entry an returns its values 
student = {
    "name": "Ajay",
    "age": 36,
    "city": "Mumbai"
}

removed_age = student.pop("age")

print(removed_age)  # 36
print(student)     # {'name': 'Ajay', 'city': 'Mumbai'}

# you can provide a fallback( message) for missing keys 
# without fallback , a missing key raises keyError

result = student.pop("phone", "Not found")
print(result) # Not found

# popitem() removes the last inserted pair:
student = {
    "name": "Ajay",
    "age": 36
}
removed_pair = student.popitem()
print(removed_pair)  # ('age', 36)
print(student)      # {'name': 'Ajay'}

# del removes an entry directly
student = {"name": "Ajay", "age": 36}

del student["age"]

print(student)
# {'name': 'Ajay'}

#clear() empties ther dictionary:
student.clear()

print(student) # {}

# setdefault(): read a value or add a default
'''
setdefault() does two things:
1. If the key exists, it returns the existing value.
2. If the key is missing, it adds the supplied default and returns it.
'''
student = {"name": "Ajay"}
city = student.setdefault("city", "Mumbai")
print(city)
# Mumbai
print(student) # {'name': 'Ajay', 'city': 'Mumbai'}

#calling it again does not replace the existing value
student.setdefault("city", "Delhi")
print(student["city"]) # Mumbai

'''
Compare:
Method	                        Missing key behavior
get("city", "Mumbai")	        Returns "Mumbai" without adding it
setdefault("city", "Mumbai")	Adds "city": "Mumbai" and returns "Mumbai"
'''

# Nested Dictionaries
# A nested dictionary is a dictionary containing another dictionary

students = {
    "S001": {
        "name": "Ajay",
        "marks": 85
    },
    "S002": {
        "name": "Ravi",
        "marks": 90
    }
}
# Access one student's record
print(students["S001"])
# {'name': 'Ajay', 'marks': 85}

#Access a value inside that record:
print(students["S001"]["name"])   # Ajay
print(students["S002"]["marks"])  # 90

#update a nested value

students["S001"]["marks"] = 95
print(students["S001"]["marks"]) # 95

#loop through the records

for student_id, details in students.items():
    print(f"{student_id}: {details['name']} - {details['marks']}")

    '''
    output 
    S001: Ajay - 95
    S002: Ravi - 90
    '''
# Combining Dictionaries 
# using update() to change an existing dictionaey 

first = {"name": "Ajay", "age": 36}
second = {"age": 37, "city": "Mumbai"}
first.update(second)
print(first) # {'name': 'Ajay', 'age': 37, 'city': 'Mumbai'}

# use | create a new combined dictipnary 
first = {"name": "Ajay", "age": 36}
second = {"age": 37, "city": "Mumbai"}
combined = first | second
print(combined) # {'name': 'Ajay', 'age': 37, 'city': 'Mumbai'}
print(first)    # {'name': 'Ajay', 'age': 36}

# Assignment versus copying As with lists , assignment does not create a copy 
original = {"name": "Ajay", "age": 36}
another = original
another["age"] = 40
print(original["age"]) # 40
print(original is another) # True

#Both Variables refer to the same dictionary 
# use copy() for a separate outer dictionary
original = {"name": "Ajay", "age": 36}
another = original.copy()
another["age"] = 40
print(original["age"])  # 36
print(another["age"])   # 40

# however copy () is a shadow copy . Nested mutable objects remain shared

original = {"marks": [80, 90]}
another = original.copy()
another["marks"].append(100)
print(original) # {'marks': [80, 90, 100]}

# Use deepcopy() when you need independent copies of nested mutable data:
import copy

original = {"marks": [80, 90]}
another = copy.deepcopy(original)

another["marks"].append(100)

print(original)  # {'marks': [80, 90]}
print(another)   # {'marks': [80, 90, 100]}

# Dictionary comprehensions
# A Dictionary comprehensions creates a dictionary using a compact expressions 

squares = {}

for number in range(1, 6):
    squares[number] = number ** 2

print(squares) # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# The equivalent comprehension:
squares = {
    number: number ** 2
    for number in range(1, 6)
}

print(squares) # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# General patterns syntax  {key_expression: value_expression for item in iterable}

# you can alos filter entries 

marks = {
    "Ajay": 85,
    "Ravi": 60,
    "Priya": 95,
    "Neha": 70
}

high_scores = {
    name: score
    for name, score in marks.items()
    if score >= 80
}

print(high_scores)  # {'Ajay': 85, 'Priya': 95}

# practical exmaple : counting words 
# dictionaries are useful for counting how often something appears 

sentence = "python is easy python is useful"
word_counts = {}

for word in sentence.split():
    word_counts[word] = word_counts.get(word, 0) + 1

print(word_counts)  # {'python': 2, 'is': 2, 'easy': 1, 'useful': 1}

'''
Understand this line 
word_counts[word] = word_counts.get(word, 0) + 1
For the first occurrence of "python":
1. "python" is missing.
2. get("python", 0) returns 0.
3. Add 1.
4. Store "python": 1.
For the second occurrence:
1. "python" already has value 1.
2. get("python", 0) returns 1.
3. Add 1.
4. Update the value to 2.
'''

# common mistakes 
# mistakes : treating a dictionary like a list
student = {"name": "Ajay", "age": 36}
# print(student[0]) # KeyError: 0 would neww to be actual key . it does not mean " the First entry"
# mistake : Changing dictionary size during iterations

marks = {"Ajay": 85, "Ravi": 40, "Priya": 95}

# Avoid deleting entries directly while iterating:
# for name in marks:
#     if marks[name] < 50:
#         del marks[name]

# build A filtered dictionary instead 

marks = {
    name: score
    for name, score in marks.items()
    if score >= 50
}

print(marks)  # {'Ajay': 85, 'Priya': 95}

# mistakes : Sharing one mutable default with fromkeys()
subjects = dict.fromkeys(["Python", "AWS"], [])
subjects["Python"].append("Lesson 1")
print(subjects) # {'Python': ['Lesson 1'], 'AWS': ['Lesson 1']}

# Create separate lists with a comprehension:
subjects = {
    name: []
    for name in ["Python", "AWS"]
}

subjects["Python"].append("Lesson 1")

print(subjects)
# {'Python': ['Lesson 1'], 'AWS': []}

# how dictionary lookup works 
# python dictionaries use a hash table to locate entries efficiently 
student["name"]

#Python uses the key’s hash to help locate the matching entry. It also checks key equality to identify the correct key.

# Complete examples : shopping carts 
cart = {
    "Notebook": {
        "price": 50,
        "quantity": 2
    },
    "Pen": {
        "price": 10,
        "quantity": 3
    }
}

# Add a product
cart["Pencil"] = {
    "price": 5,
    "quantity": 4
}

# Update the quantity of an existing product
cart["Pen"]["quantity"] = 5

grand_total = 0

for product, details in cart.items():
    price = details["price"]
    quantity = details["quantity"]

    item_total = price * quantity
    grand_total += item_total

    print(
        f"{product}: "
        f"₹{price} × {quantity} = ₹{item_total}"
    )

print(f"\nGrand total: ₹{grand_total}")

'''
output
Notebook: ₹50 × 2 = ₹100
Pen: ₹10 × 5 = ₹50
Pencil: ₹5 × 4 = ₹20

Grand total: ₹170
'''

'''
List versus dictionary
Feature	            List	                    Dictionary
Example	            ["Ajay", 36]	            {"name": "Ajay", "age": 36}
Access	            By position: details[0]	    By key: details["name"]
Main purpose	    Store a sequence of items	Associate keys with values
Duplicates	        Items can repeat	        Keys must be unique
Order	            Preserves item order	    Preserves insertion order
Choose a list when position or sequence is useful. Choose a dictionary when each value needs a meaningful label or lookup key.
'''

'''
practice 
book = {
    "title": "Learning Python",
    "price": 500,
    "stock": 10
}
Try to:
1. Print the book’s title.
2. Change the price to 450.
3. Add "author": "Ajay".
4. Reduce the stock by 2.
5. Use get() to read a missing "publisher" key with the default "Unknown".
6. Print every key and value using a loop.
'''
#solutions 
book = {
    "title": "Learning Python",
    "price": 500,
    "stock": 10
}
# 1. Print the book’s title
print(book["title"]) # Learning Python
#2. Change the price to 450
book["price"] = 450
print(book["price"]) # 450

# 3. Add "author": "Ajay"
book["author"] = "Ajay"
print(book) # {'title': 'Learning Python', 'price': 450, 'stock': 10, 'author': 'Ajay'}

# 4. Reduce the stock by 2
book["stock"] -= 2
print(book["stock"]) # 8

# 5. Read "publisher" with the default "Unknown"
publisher = book.get("publisher", "Unknown")
print(publisher)  #    Unknown

#6. Print every key and value using a loop
for key, value in book.items():
    print(f"{key}: {value}")

'''
output 
title: Learning Python
price: 450
stock: 8
author: Ajay
'''


