# Nest if elif else .
name=(str(input("Enter the Name of Student : ")))
mark1=(int(input("Enter the Marks1: ")))
mark2=(int(input("Enter the Mark2: ")))
mark3=(int(input("Enter the Mark3: ")))
total = mark1 + mark2 + mark3
percent = (total  / 3)
#Use an f-string — recommended
#Put f before the quotes and place variables inside {}:
print(f"total marks for the student {name} : " , total )
print(f"Percentage  for the student {name} : " , percent )

# write a if Nest Loop to findout whether
#  Destination(above >75) 
# Firstclass > 60 and < 75 
# Secondclass (> 45 and < 60)   
# Passclass (> 35 and < 45) 
# Fail ( < 35)
if (percent >=75):
    print("Destinations")
    grade="Destinations"
elif(percent < 75 and percent >= 60):
    print("FirstClass")
elif(percent < 60 and percent >= 45):
    print("SecondClass ")
elif(percent < 45 and percent >= 35):
    print("passClass")
else  : 
    print("Fail")         
          