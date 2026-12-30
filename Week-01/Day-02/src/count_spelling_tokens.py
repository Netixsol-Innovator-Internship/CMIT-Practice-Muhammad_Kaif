import pandas as pd
import tiktoken

# Select the tokenizer
encoding = tiktoken.get_encoding("o200k_base")

# Read spelling comparison data
df = pd.read_csv("data/spelling_comparison.csv")

# Create a separate results list
results = []

# Count tokens for each spelling
for _, row in df.iterrows():
    results.append(
        {
            "word": row["word"],
            "spelling_1": row["spelling_1"],
            "spelling_1_tokens": len(encoding.encode(str(row["spelling_1"]))),
            "spelling_2": row["spelling_2"],
            "spelling_2_tokens": len(encoding.encode(str(row["spelling_2"]))),
            "spelling_3": row["spelling_3"],
            "spelling_3_tokens": len(encoding.encode(str(row["spelling_3"]))),
        }
    )

# Convert results into a DataFrame
results_df = pd.DataFrame(results)

# Save results separately
results_df.to_csv("data/spelling_token_counts.csv", index=False, encoding="utf-8-sig")

print("Spelling token counting completed!")
print(results_df)
