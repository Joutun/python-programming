height_cm = float(input("Enter height (cm): "))
weight_kg = float(input("Enter weight (kg): "))

height_m = height_cm / 100
bmi = round(weight_kg / (height_m ** 2), 1)

if bmi <= 17:
    category = "Severe underweight"
elif bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"
elif bmi < 30:
    category = "Overweight"
elif bmi < 35:
    category = "Obese class I"
else:
    category = "Obese class II"

print(f"BMI is {bmi} ({category})")

target_bmi = float(input("Enter target BMI: "))
target_weight = target_bmi * (height_m ** 2)
difference = round(weight_kg - target_weight, 1)

if difference < 0:
    print(f"The target BMI corresponds to a weight {abs(difference)} kg higher.")
else:
    print(f"The target BMI corresponds to a weight {difference} kg lower.")

print("Thank you for using the program.")
