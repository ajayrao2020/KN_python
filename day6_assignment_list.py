#Complete example: student marks
#This program combines lists, loops, functions, and a comprehension:
student_name = "Ajay"
marks = [78, 85, 92, 67, 88]

# Add another subject's marks
marks.append(90)

# Correct the first subject's marks
marks[0] = 80

# Show marks with subject numbers
print(f"Student: {student_name}")

for subject, score in enumerate(marks, start=1):
    print(f"Subject {subject}: {score}")

# Calculate results
total = sum(marks)
average = total / len(marks)

print(f"\nTotal: {total}")
print(f"Average: {average:.2f}")
print(f"Highest: {max(marks)}")
print(f"Lowest: {min(marks)}")

# Select scores of 85 or above
high_scores = [score for score in marks if score >= 85]

print(f"High scores: {high_scores}")

# Display a sorted copy
print(f"Sorted marks: {sorted(marks)}") #f"{average:.2f}", .2f displays the number with two digits after the decimal point.