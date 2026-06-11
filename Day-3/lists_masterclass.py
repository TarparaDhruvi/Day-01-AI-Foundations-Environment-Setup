# 1. Creating lists
students = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
scores   = [88, 92, 75, 96, 83]

# 2. Basic operations
print(f"\nStudents : {students}")
print(f"Scores   : {scores}")
print(f"Count    : {len(students)}")
print(f"Highest  : {max(scores)}")
print(f"Lowest   : {min(scores)}")
print(f"Average  : {sum(scores)/len(scores):.2f}")


# 3. Indexing
print(f"\nFirst    : {students[0]} — {scores[0]}")
print(f"Last     : {students[-1]} — {scores[-1]}")

# 4. Add / Remove
students.append("Frank")
scores.append(89)
print(f"After append: {students}")

students.insert(2, "Grace")
scores.insert(2, 91)
print(f"After Insert: {students}")

students.remove("Bob")
scores.pop(1)
print(f"After remove: {students}")


# 5. Sorting
sorted_scores = sorted(scores, reverse=True)
print(f"\nSorted (desc): {sorted_scores}")

# 6. List comprehension
high_scorers = [students[i] for i, s in enumerate(scores) if s >= 90]
print(f"High scorers (>=90): {high_scorers}")

score_grades = ["A" if s >= 90 else "B" if s >= 80 else "C" for s in scores]
print(f"Grades: {score_grades}")


# 7. Zip and enumerate
print("\n--- Full Report ---")
for i, (name, score, grade) in enumerate(zip(students, scores, score_grades), 1):
    print(f" {i}. {name:<10} | Score: {score} | Grade: {grade}")