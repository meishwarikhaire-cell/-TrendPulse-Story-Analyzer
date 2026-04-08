# -----------------------------------------
# Task 3: Analysis with Pandas & NumPy
# -----------------------------------------

import pandas as pd
import numpy as np

# -------------------------------
# STEP 1: LOAD DATA
# -------------------------------

file_path = "data/trends_clean.csv"

df = pd.read_csv(file_path)

print("Loaded data:", df.shape)

# Show first 5 rows
print("\nFirst 5 rows:")
print(df.head())


# -------------------------------
# BASIC STATS (PANDAS)
# -------------------------------

avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print("\nAverage score   :", round(avg_score, 2))
print("Average comments:", round(avg_comments, 2))


# -------------------------------
# STEP 2: NUMPY ANALYSIS
# -------------------------------

scores = df["score"].values

print("\n--- NumPy Stats ---")

# Mean, Median, Std
print("Mean score   :", np.mean(scores))
print("Median score :", np.median(scores))
print("Std deviation:", np.std(scores))

# Max & Min
print("Max score    :", np.max(scores))
print("Min score    :", np.min(scores))


# Most stories category
top_category = df["category"].value_counts().idxmax()
count = df["category"].value_counts().max()

print(f"\nMost stories in: {top_category} ({count} stories)")


# Most commented story
top_story = df.loc[df["num_comments"].idxmax()]

print("\nMost commented story:")
print(f'"{top_story["title"]}" — {top_story["num_comments"]} comments')


# -------------------------------
# STEP 3: ADD NEW COLUMNS
# -------------------------------

# Engagement = comments per score
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# Popular if score > average
df["is_popular"] = df["score"] > avg_score


# -------------------------------
# STEP 4: SAVE FILE
# -------------------------------

output_path = "data/trends_analysed.csv"

df.to_csv(output_path, index=False)

print(f"\n✅ Saved to {output_path}")