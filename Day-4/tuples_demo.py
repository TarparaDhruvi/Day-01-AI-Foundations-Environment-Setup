# tuples_demo.py
# Day 04 — Tuples in Action

print("=" * 50)
print("              TUPLES MASTERCLASS")
print("=" * 50)

# 1. Student records as tuples (immutable records)
students = [
    ("Arjun",    21,  8.75, "Mumbai"),
    ("Priya",    22,  9.10, "Delhi"),
    ("Rahul",    20,  7.50, "Bangalore"),
    ("Sneha",    23,  8.90, "Chennai"),
    ("Vikram",    21,  6.80, "Pune"),
]

print("\n--- Student Records ---")
for rank, (name, age, cgpa, city) in enumerate(students, 1):
    print(f" {rank}. {name:<10} | Age: {age} | CGPA: {cgpa:.2f} | City: {city}")
          
# 2. Sorting tuples
by_cgpa = sorted(students, key=lambda x: x[2], reverse=True)
print("\n--- Ranked by CGPA ---")
for rank, (name, age, cgpa, city) in enumerate(by_cgpa, 1):
    print(f"rank {rank}: {name:<10} - {cgpa:.2f}")

# 3. Tuple unpacking in functions
def get_stats(numbers):
    """Return multiple value as a tuple."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

marks = [78, 92, 85, 96, 71, 88]
low, high, avg = get_stats(marks)
print(f"\n marks stat -> Min: {low}, Max: {high}, Avg: {avg:.2f}")

# 4. Named tuples (preview of advanced usage)
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
RGB = namedtuple("RGB", ["red", "green", "blue"])

p = Point(3, 7)
c = RGB(255, 138, 0)
print(f"\nPoint  : x={p.x}, y={p.y}")
print(f"Colour : R={c.red}, G={c.green}, B={c.blue}")