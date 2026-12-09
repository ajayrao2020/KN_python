'''
 Python’s os module lets your program interact with the operating system.
 You can use it to find your working directory, 
 create folders, list files, read environment variables,
 and rename or remove files. It comes with Python, 
 so you can start with 
 "import os"
'''
#Understand where your program is working
import os
print(os.getcwd())

'''
os.getcwd() returns the current working directory.
 Python starts from this folder when you give it a relative 
 path like "reports/summary.txt".
'''
print(os.listdir()) # dir list of the current directory
print(os.path.join(os.getcwd(), "summary.txt"))
print("*"*100)
#Build and inspect paths with os.path
#Use os.path.join() to assemble path parts. 
# Python chooses the appropriate path separator for your operating system.
import os
file_path = os.path.join("reports", "summary.txt")
print(file_path)                        # reports/summary.txt on macOS or Linux
print(os.path.abspath(file_path))        # Full path clfrom the current directory
print(os.path.basename(file_path))       # summary.txt
print(os.path.dirname(file_path))        # reports
print(os.path.splitext(file_path))       # ('reports/summary', '.txt') on macOS or Linux

#Create, rename, and remove a file
import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as workspace:
    reports_folder = os.path.join(workspace, "reports")
    os.mkdir(reports_folder)

    original_path = os.path.join(reports_folder, "draft.txt")
    final_path = os.path.join(reports_folder, "final.txt")

    # Create the file and write some text.
    with open(original_path, "w", encoding="utf-8") as report:
        report.write("Python practice report\n")

    print(f"Before renaming: {os.listdir(reports_folder)}")

    os.rename(original_path, final_path)
    print(f"After renaming: {os.listdir(reports_folder)}")

    os.remove(final_path)
    print(f"After removing: {os.listdir(reports_folder)}")

    os.rmdir(reports_folder)

