# personal_info_card.py
# Day 02 Mini Project - Interactive Personal Info Card

from datetime import date

print("=" * 45)
print("     PERSONAL INFO CARD GENERATOR")
print("=" * 45)

# Collect user input (always strings from input)
name        = input("Full Name       : ")
city        = input("City            : ")
birth_year  = int(input("Birth Year      : "))
cgpa_str    = input("CGPA (e.g. 8.5) : ")
cgpa        = float(cgpa_str)
field       = input("Field of Study  : ")

currect_year = date.today().year
age = currect_year - birth_year
percentage = cgpa * 10
grade           = "A+" if cgpa >= 9 else "A" if cgpa >= 8 else "B+" if cgpa >= 7 else "B"

# Display the card

print("\n" + "=" * 45)
print("            YOUR PROFILE CARD")
print("=" * 45)
print(f"  👤 Name       : {name}")
print(f"  📍 City       : {city}")
print(f"  🎂 Age        : {age} years old")
print(f"  📚 Field      : {field}")
print(f"  🎓 CGPA       : {cgpa} / 10.0")
print(f"  📊 Percentage : {percentage:.1f}%")
print(f"  🏅 Grade      : {grade}")
print("=" * 45)
print(f"  ✅ Data types used:")
print(f"     name={type(name).__name__}, age={type(age).__name__},",
      f"cgpa={type(cgpa).__name__}, grade={type(grade).__name__}")
print("=" * 45)

 