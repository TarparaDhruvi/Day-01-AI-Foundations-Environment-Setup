# operators_demo.py
# Day 02 - All Operators

a, b = 17, 5

print("=" * 30)
print(f"  a = {a}, b = {b}")
print("=" * 30)
print(f"  a + b  = {a + b}")
print(f"  a - b  = {a - b}")
print(f"  a * b  = {a * b}")
print(f"  a / b  = {a / b}")
print(f"  a // b = {a // b}   (floor div)")
print(f"  a % b  = {a % b}    (remainder)")
print(f"  a ** b = {a ** b}  (power)")

print("\n--- Comparisons ---")
print(f"  a > b   : {a > b}")
print(f"  a == b  : {a == b}")
print(f"  a != b  : {a != b}")

print("\n--- Logical ---")
print(f"  a>10 and b>3 : {a > 10 and b > 3}")
print(f"  a<10 or  b>3 : {a < 10 or  b > 3}")
print(f"  not(a == b)  : {not(a == b)}")