import pandas as pd

# Read token counts generated in Task 2
df = pd.read_csv("data/token_counts.csv")

# Expected daily message volume
messages_per_day = 200

# Language and corresponding token-count columns
languages = {
    "English": "english_tokens",
    "Roman Urdu": "roman_urdu_tokens",
    "Urdu": "urdu_tokens",
}

results = []

for language, column in languages.items():
    total_tokens = df[column].sum()
    sentence_count = df[column].count()

    average_tokens = total_tokens / sentence_count
    daily_tokens = average_tokens * messages_per_day

    results.append(
        {
            "language": language,
            "messages_per_day": messages_per_day,
            "sample_total_tokens": total_tokens,
            "sample_sentence_count": sentence_count,
            "average_tokens_per_message": round(average_tokens, 2),
            "estimated_daily_input_tokens": round(daily_tokens),
        }
    )

# Create the results DataFrame
results_df = pd.DataFrame(results)

# Save the calculated results separately
results_df.to_csv("data/daily_token_calculation.csv", index=False)

print("Daily token calculation:")
print(results_df.to_string(index=False))

print("\nResults saved to data/daily_token_calculation.csv")
