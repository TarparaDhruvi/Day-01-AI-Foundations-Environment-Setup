# # text_analyzer.py
# # Day 03 Mini Project — Text Analyzer
# # Simulates basic NLP preprocessing used in AI/ML

# def analyze_text(text):
#     """Analyze a piece of text and return statistics."""

#     # Clean the text
#     cleaned = text.strip().lower()

#     # Basic stats
#     char_count      = len(text)
#     char_no_spaces  = len(text.replace(" ", ""))
#     words           = cleaned.split()
#     word_count      = len(words)
#     sentences       = text.split(".")
#     sentence_count  = len([s for s in sentences if s.strip()])
#     unique_words    = list(set(words))
#     unique_count    = len(unique_words)

#     # Most frequent word
#     word_freq = {}
#     for word in words:
#         word = word.strip(".,!?;:'\"")
#         word_freq[word] = word_freq.get(word, 0) + 1
#     most_common = max(word_freq, key=word_freq.get)

#     # Average word length
#     avg_word_len = sum(len(w) for w in words) / word_count if word_count else 0

#     # Display results
#     print("\n" + "=" * 50)
#     print("         TEXT ANALYSIS REPORT")
#     print("=" * 50)
#     print(f"  {'Characters (total)':<25}: {char_count}")
#     print(f"  {'Characters (no spaces)':<25}: {char_no_spaces}")
#     print(f"  {'Words':<25}: {word_count}")
#     print(f"  {'Unique words':<25}: {unique_count}")
#     print(f"  {'Sentences':<25}: {sentence_count}")
#     print(f"  {'Avg word length':<25}: {avg_word_len:.2f} chars")
#     print(f"  {'Most frequent word':<25}: '{most_common}' ({word_freq[most_common]}x)")
#     print(f"  {'Vocabulary richness':<25}: {unique_count/word_count:.1%}")
#     print("=" * 50)

#     # Top 5 words
#     top5 = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]
#     print("  Top 5 words:")
#     for rank, (word, freq) in enumerate(top5, 1):
#         bar = "█" * freq
#         print(f"    {rank}. '{word:<15}' {bar} ({freq})")
#     print("=" * 50)


# # Test with sample AI-related text
# sample = """
# Artificial intelligence is transforming the world. Machine learning and deep learning
# are subsets of artificial intelligence. Deep learning uses neural networks.
# Neural networks learn from data. Data is the fuel of artificial intelligence.
# Every AI engineer must understand data and machine learning.
# """
# analyze_text(sample)

# # Interactive mode
# print("\n--- Try your own text ---")
# user_text = input("Paste any text (or press Enter to skip): ")
# if user_text.strip():
#     analyze_text(user_text)

# grade_book.py

students = ["Arjun", "Priya", "Rahul", "Sneha", "Vikram",
            "Anita", "Karthik", "Meera", "Rohan", "Divya"]

marks = [92, 78, 45, 88, 63, 95, 71, 82, 56, 99]


# Function to assign grade
def get_grade(mark):
    if mark >= 95:
        return "A+"
    elif mark >= 85:
        return "A"
    elif mark >= 75:
        return "B+"
    elif mark >= 65:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "F"


# List Comprehension #1
grades = [get_grade(mark) for mark in marks]

# List Comprehension #2
status = ["PASS" if mark >= 50 else "FAIL" for mark in marks]

# Statistics
average = sum(marks) / len(marks)

highest = max(marks)
lowest = min(marks)

highest_student = students[marks.index(highest)]
lowest_student = students[marks.index(lowest)]

pass_count = sum(1 for mark in marks if mark >= 50)
fail_count = len(marks) - pass_count


# String Methods
title = "student grade book".upper()
highest_student = highest_student.title()
lowest_student = lowest_student.title()

print("=" * 50)
print(title.center(50))
print("=" * 50)

print(f"{'#':<3} {'Name':<10} {'Marks':<6} {'Grade':<5} {'Status'}")
print("-" * 50)

for i, (name, mark, grade, stat) in enumerate(
        zip(students, marks, grades, status), start=1):

    print(f"{i:<3} {name:<10} {mark:<6} {grade:<5} {stat}")

print("=" * 50)
print(f"Class Average : {average:.1f}")
print(f"Highest Score : {highest} ({highest_student})")
print(f"Lowest Score  : {lowest} ({lowest_student})")
print(f"Pass Count    : {pass_count}")
print(f"Fail Count    : {fail_count}")
print("=" * 50)