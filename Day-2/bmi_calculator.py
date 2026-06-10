# bmi_calculator.py
# Day 02 Homework - BMI Calculator

# Requirements:
# 1. Take name, weight (kg), height (cm) as input
# 2. Convert height from cm to meters
# 3. Calculate BMI = weight / height²
# 4. Classify: Underweight / Normal / Overweight / Obese
# 5. Display a formatted health card
# 6. Use at least: int, float, str, bool, comparison operators, f-strings

# Starter code:
name   = input("Name   : ")
weight = float(input("Weight (kg): "))
height = float(input("Height (cm): "))

height_m = height / 100
bmi = weight / (height_m ** 2)

if bmi < 18.5:
	category = "Underweight"
elif bmi < 25:
	category = "Normal"
elif bmi < 30:
	category = "Overweight"
else:
	category = "Obese"
	
is_healthy = category == "Normal"

# Display Health Card
print("\n====== HEALTH CARD ======")
print(f"Name         : {name}")
print(f"Weight       : {weight:.2f} kg")
print(f"Height       : {height:.2f} cm")
print(f"Height (m)   : {height_m:.2f} m")
print(f"BMI          : {bmi:.2f}")
print(f"Category     : {category}")
print(f"Healthy?     : {is_healthy}")

# Display card with all data types labelled

print("\n====== HEALTH CARD ======")
print(f"Name         : {name}")
print(f"Weight       : {weight:.2f} kg")
print(f"Height       : {height:.2f} cm")
print(f"Height (m)   : {height_m:.2f} m")
print(f"BMI          : {bmi:.2f}")
print(f"Category     : {category}")
print(f"Healthy?     : {is_healthy}")