# # dicts_demo.py
# # Day 04 — Dictionaries in Action

# print("=" * 50)
# print("       DICTIONARIES MASTERCLASS")
# print("=" * 50)

# # 1. Model configuration dictionary (real AI use case)
# model_config = {
#     "model_name" : "RandomForest",
#     "n_estimstors" : 100,
#     "max_depth" : 5,
#     "learning_rate" : 0.01,
#     "random_stat" : 42,
#     "features" : ["age", "income", "scores"],
#     "hyperparam" :{"min_samples_split" : 2, "min_samples_leaf" : 1}
# }

# print("\n--- Model Config ---")
# for key, value in model_config.items():
#     print(f" {key:<20}: {value}")


# # 2. Word frequency (classic NLP task)
# print("\n--- Word Frequency ---")
# text = "data science is great and data is the future of ai and ml and ai"
# words = text.split()
# word_freq = {}
# for word in words:
#     word_freq[word] = word_freq.get(word, 0) + 1


# # Sort by frequency
# for word, freq in sorted(word_freq.items(), key=lambda x: x[1], reverse=True):
#     bar = "█" * freq
#     print(f"  {word:<12}: {bar} ({freq})")



# 3. Inverted index (used in search engines)
print("\n--- Inverted Index ---")
documents = {
    "doc1" : "machinr laerning is powerful",
    "doc2" : "deep learning is uses neural networks",
    "doc3" : "machine laerning and deep learning is overlap"
}

inverted = {}
for doc_id, content in documents.items():
    for word in content.split():
        if word not in inverted:
            inverted[word] = []
        if doc_id not in inverted[word]:
            inverted[word].append(doc_id)

search_word = "learning"
print(f"  {'search_word'} found in: {inverted.get(search_word, [])}")