# type_conversion.py
# Day 02 - Type Casting

print("--- int() conversions ---")
print(int("100"))     
print(int(9.99))      
print(int(True))       
print(int(False))      

print("\n--- float() conversions ---")
print(float("3.14"))
print(float(42))


print("\n--- str() conversions ---")
print(str(255))
print(str(3.14))
print(str(True))

print("\n--- bool() conversions ---")
for val in[0, 1, -5, "", "hello", [], None, 0.0]:
    print(f"bool({repr(val):>10}) = {bool(val)}")