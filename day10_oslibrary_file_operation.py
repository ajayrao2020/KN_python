#file Operation 
import os
print(os.getcwd()) #get current working directory
# it will open the file and read the content of the file and 
# also check if it is exist or not.

def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        print(content)

    except FileNotFoundError:
        print(f"{filename} was not found in the current directory.")


read_file("hello.txt") # it will give the content of the file .
print("*"*10)

#example 2 - same above program to read content file.
def read_file(filename):
    with open(filename, encoding="utf-8") as file:
        print(file.read())
        


read_file("hello.txt")
print("*"*20)

#example 3 this will count the number of the words 
import os

def read_file(filename):
    print("Reading file:", os.path.abspath(filename))

    with open(filename, encoding="utf-8") as file:
        content = file.read()
        print(content)
    print("File content:", repr(content))
    print("Number of words:", len(content.split()))

read_file("hello.txt")

#example 4 with file.readlines()
def read_file(filename):
    with open(filename, encoding="utf-8") as file:
        lines = file.readlines()

    word_count = 0

    for line in lines:
        print(line, end="")
        word_count += len(line.split())

    print(f"\nNumber of words: {word_count}")


read_file("hello.txt")

'''
Example 4
file.readlines() reads all lines into a list.
line.split() splits each line into words.
word_count += adds each line’s word count to the total.
end="" prevents extra blank lines when printing.

Feature	        file.read()	                    file.readlines()
-------------- ----------------------------     -----------------------
Returns	        One string	                    A list of strings
Reads	        All remaining content	        All remaining lines
Useful for	    Working with the whole text	    Working with individual lines
                'Hello Ajay\nWelcome to Python' ['Hello Ajay\n', 'Welcome to Python']
'''
'''
python file operations
-------------------------
Operation	        Method or mode    Purpose
-----------         --------------    ----------
Read everything	    read()	          Returns one string
Read one line	    readline()	      Returns the next line
Read all lines	    readlines()	      Returns a list of lines
Write	            "w"	              Creates a file or replaces its contents
Append	            "a"	              Adds text at the end
Create only	        "x"	              Creates a file; fails if it already exists
Move position	    seek()	          Changes where reading or writing starts
Check position	    tell()	          Returns the current position
Rename	            Path.rename()	  Changes a filename
Delete	            Path.unlink()	  Removes a file

'''
# Example "write text to a file "
#Remember: "w" removes any existing content before writing.
def write_file(filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Hello Ajay\n")
        file.write("Welcome to Python\n")

write_file("notes.txt") # write in the file.s 

#Append text 
#Mode "a" keeps the existing text and adds new text at the end. 
# It also creates the file if needed.
def append_file(filename):
    with open(filename, "a", encoding="utf-8") as file:
        file.write("I am learning file operations\n")

append_file("notes.txt") # append the line at the end of file.

# read one line at a time 
# each call to readline() reads the next line 
#At the end of the file, readline() returns "".
with open("notes.txt", encoding="utf-8") as file:
    print(file.readline(), end="")
    print(file.readline(), end="")
    print(file.readline(), end="")

# Loop through a file
# This is a simple way to process lines without loading the entire file into memory:
with open("notes.txt", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        print(f"{line_number}: {line.rstrip()}")
'''
output 
1: Hello Ajay
2: Welcome to Python
3: I am learning file operations
enumerate() provides line numbers. 
rstrip() removes trailing whitespace, including the newline.
'''
# Count lines, words, and characters
def count_file(filename):
    with open(filename, encoding="utf-8") as file:
        content = file.read()

    print("Lines:", len(content.splitlines()))
    print("Words:", len(content.split()))
    print("Characters:", len(content))
count_file("notes.txt")

#Read the file again using seek()
with open("notes.txt", encoding="utf-8") as file:
    print(file.read())

    file.seek(0)  # Return to the beginning

    print(file.read())

# Write multiple strings using writelines()
# it will create a file course.txt
lines = [
    "Python\n",
    "AWS\n",
    "Azure\n"
]

with open("courses.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

#Create a file without replacing an existing file
try:
    with open("new_notes.txt", "x", encoding="utf-8") as file:
        file.write("My new notes\n")
except FileExistsError:
    print("This file already exists.")

# check, rename and delete files 
# pathlib provides convenient file management methods:
from pathlib import Path

path = Path("courses.txt")

if path.is_file():
    print("File exists")

# rename the file
from pathlib import Path

Path("courses.txt").rename("subjects.txt")

# delete the renamed file
from pathlib import Path

Path("subjects.txt").unlink()

# Deleting removes the file, so use a practice file.


#Handle common file errors
#A useful practice sequence is: 
#create → write → read → append → count words → rename → delete.
def read_file(filename):
    try:
        with open(filename, encoding="utf-8") as file:
            print(file.read())

    except FileNotFoundError:
        print("File not found.")

    except PermissionError:
        print("You do not have permission to read this file.")


read_file("notes.txt")

