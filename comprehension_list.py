# same program in  the regular 
print("regular loop")
numbers = [1, 2, 3]
doubled = []

for number in numbers:
    doubled.append(number * 2)

    
print ("Comprehension ")
print(doubled)  # [2, 4, 6]
numbers = [1, 2, 3]
doubled = [number * 2 for number in numbers]
print(doubled)  # [2, 4, 6]