# variables_basics.py
# Day 02 - Variables and Data Types

# Declare variablr for every type.
student_name = "Arjun Sharma"
student_age = 21
student_cgpa = 8.75
is_enrolled = True
scholarship = None

# Print with type info
print("=" * 45)
print("STUDENT RECORD")
print("=" * 45)
print(f"Name:  {student_name} ({type(student_name).__name__})")
print(f"Name:  {student_age} ({type(student_age).__name__})")
print(f"Name:  {student_cgpa} ({type(student_cgpa).__name__})")
print(f"Name:  {is_enrolled} ({type(is_enrolled).__name__})")
print(f"Name:  {scholarship} ({type(scholarship).__name__})")
print("=" * 45)