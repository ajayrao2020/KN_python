# module  module_day1_assignment.py
'''
For example, 5 feet 9 inches becomes
 5 × 12 + 9 = 69 inches. Since one inch is 0.0254 metres, 
the height is 1.7526 metres.
'''


import  module_day1_assignment

weight_kg = float(input("Enter your weight in kg: "))
height_feet = int(input("Enter the feet part of your height: "))
height_inches = float(input("Enter the inches part of your height: "))

bmi = module_day1_assignment.calculate_bmi(weight_kg, height_feet, height_inches)

print(f"Your BMI is {bmi:.2f}")