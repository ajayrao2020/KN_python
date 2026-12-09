class Healthcare:
    @staticmethod
    def calculate_bmi(weight_kg, feet, inches):
        total_inches = feet * 12 + inches
        height_m = total_inches * 0.0254
        return weight_kg / (height_m ** 2)


bmi = Healthcare.calculate_bmi(70, 5, 9)
print(f"BMI = {bmi:.2f}")