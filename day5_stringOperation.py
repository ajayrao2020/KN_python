#A string is text enclosed in quotes. A string method is a built-in function used to work with that text.
# String methods 

# change Letter Case

print ("***"*10)
print("Change Letter Case")
text = "hello python"

print(text.upper())       # HELLO PYTHON
print(text.lower())       # hello python
print(text.capitalize())  # Hello python
print(text.title())       # Hello Python
print(text.swapcase())    # HELLO PYTHON
print ("***"*10)
# Remove whitespace from the ends 
text = "   Python   "
print("Remove whitespace from the ends ")
print(repr(text.strip()))   # 'Python'
print(repr(text.lstrip()))  # 'Python   '
print(repr(text.rstrip()))  # '   Python'

print ("***"*10)
print("Example of the Strip methods")
text = "   Hello Python   "
print("Original:", repr(text))
print("strip(): ", repr(text.strip()))
print("lstrip():", repr(text.lstrip()))
print("rstrip():", repr(text.rstrip()))
text = "   Hello Python   "
# Removing specific characters
print ("***"*10)
word = "***Hello Python***"
print("Remove Specific Characters")
print("\nRemoving '*' characters:")
print("strip(): ", word.strip("*"))  #strip whitepace from both ends 
print("lstrip():", word.lstrip("*")) #lstrip whitespace from the left (start)
print("rstrip():", word.rstrip("*")) #rstrip whitespace from the right (end) 
print ("***"*10)
# Replace Text 
print("Replace Text")
text = "I like Java"

print(text.replace("Java", "Python"))  # I like Python
print ("***"*10)

# Split a string into a list
fruits = "apple,banana,mango"
print("split a string into a list")
print(fruits.split(","))
# ['apple', 'banana', 'mango']
# Split a string with primt statement 
print ("***"*10)
print("Hello   Python".split())
# ['Hello', 'Python']
print ("***"*10)
# join Strings together 
print("join Strings together")
words = ["Hello", "Python"]
print(" ".join(words))  # Hello Python
print("-".join(words))  # Hello-Python
print ("***"*10)
#find and count text 
print("find and Count Text")
text = "banana"

print(text.find("na"))   # 2: position of the first match
print(text.find("z"))    # -1: not found
print(text.index("na"))  # 2
print(text.count("na"))  # 2: number of non-overlapping matches
print ("***"*10)
#check the beginning or end 
print("Check the beginning or End")
filename = "notes.pdf"

print(filename.startswith("notes"))  # True
print(filename.endswith(".pdf"))     # True
print ("***"*10)
#Check what a string contains
print(" Check what a string Contains")
print("Python".isalpha())     # True: only letters
print("123".isdigit())        # True: only digits
print("Python123".isalnum())  # True: only letters and digits
print("   ".isspace())        # True: only whitespace
print("python".islower())     # True: cased letters are lowercase
print("PYTHON".isupper())     # True: cased letters are uppercase
print ("***"*10)

#Remove an exact prefix or suffix 
print("Mr. Ajay".removeprefix("Mr. "))     # Ajay
print("report.pdf".removesuffix(".pdf"))   # report

# Example with System-time 
from datetime import datetime
print("**"*10)
print ("Example with System-time")
current_time = datetime.now().strftime("%H:%M:%S")

print(current_time)             # Example: 18:30:45
print(current_time.split(":"))  # ['18', '30', '45']
print(current_time[:2])         # '18'
print("**"*10)