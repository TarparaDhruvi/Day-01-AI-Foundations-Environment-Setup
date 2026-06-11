# strings_masterclass.py
# Day 03 — String Operations & Methods

print("=" * 50)
print("         STRING MASTERCLASS")
print("=" * 50)

# 1. Indexing & Slicing
text = "Data Science & AI"
print(f"\nOriginal   : {text}")
print(f"First char : {text[0]}")
print(f"Last char  : {text[-1]}")
print(f"Slice [0:4]: {text[0:4]}")
print(f"Reversed   : {text[::-1]}")

# 2. String methods
sentence = "  machine learning is the future of AI  "
print(f"\n Raw: '{sentence}'")
print(f"\n Stripped: '{sentence.strip()}'")
print(f"\n Upper: '{sentence.strip().upper()}'")
print(f"\n Title: '{sentence.strip().title()}'")
print(f"\n Word count: '{sentence.strip().split()}'")

# 3. Search and replace
print(f"\n Contain AI: {'AI' in sentence.upper()}")
print(f"Replace: {sentence.strip().replace('machine learning', 'deep lerning')}")

# 4. Split and join
csv_line = "Alice,28,Data Scientist,Mumbai,92000"
fields = csv_line.split(",")
print(f"\nCSV split: {fields}")
print(f"Name  : {fields[0]}")
print(f"Age   : {fields[1]}")
print(f"Role  : {fields[2]}")
print(f"City  : {fields[3]}")
print(f"Salary: ₹{int(fields[4]):,}")

# Rejoin with pipe separator
print(f"Rejoined: {'  | '.join(fields)}")


# 5. f-string formatting
print("\n--- Formatting Demo ---")
name   = "Arjun"
score  = 94.5678
amount = 1250000
print(f"{'Name':<12}: {name}")
print(f"{'Score':<12}: {score:.2f}")
print(f"{'Amount':<12}: ₹{amount:,}")
print(f"{'Percentage':<12}: {score/100:.1%}")