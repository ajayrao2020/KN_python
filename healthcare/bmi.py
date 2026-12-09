from .conversions import feet_inches_to_metres


def calculate_bmi(weight_kg, height_feet, height_inches):
    height_m = feet_inches_to_metres(height_feet, height_inches)
    return weight_kg / (height_m ** 2)