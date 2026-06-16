# sets_demo.py
# Day 04 — Sets in Action

print("=" * 50)
print("           SETS MASTERCLASS")
print("=" * 50)

# 1. Data deduplication
raw_data = [101, 202, 101, 303, 202, 404, 303, 505, 101]
clean = list(set(raw_data))
print(f"\n raw record: {len(raw_data)}")
print(f"After dedup: {len(clean)}")
print(f"Duplicates: {len(clean)} - {len(clean)}")


# 2. Feature comparison for ML models
model_A_features = {"age", "income", "credit_score", "debt_ratio", "employment_years"}
model_B_features = {"age", "income", "savings", "debt_ratio", "num_accounts"}

print("\n--- Feature Set Analysis ---")
print(f"Model A features   : {len(model_A_features)}")
print(f"Model B features   : {len(model_B_features)}")
print(f"Common features    : {model_A_features & model_B_features}")
print(f"Only in model A    : {model_A_features - model_B_features}")
print(f"Only in model B    : {model_A_features - model_B_features}")
print(f"All unique seats   : {len(model_A_features | model_B_features)}")


# 3. Set operations with user tags (recommendation system concept)
user1_interests = {"python", "machine_learning", "data_viz", "sql", "statistics"}
user2_interests = {"python", "deep_learning",    "pytorch",  "sql", "transformers"}

common     = user1_interests & user2_interests
different  = user1_interests ^ user2_interests
recommend  = user2_interests - user1_interests

print("\n--- Content Recommendation ---")
print(F"Shared interest: {common}")
print(F"Recommend to User 1: {recommend}")