def calculate_bmi(weight_kg, height_feet, height_inches):
    total_inches = (height_feet * 12) + height_inches
    height_m = total_inches * 0.0254
    return weight_kg / (height_m ** 2)