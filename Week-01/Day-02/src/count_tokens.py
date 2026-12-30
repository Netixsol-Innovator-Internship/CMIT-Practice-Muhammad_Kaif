import pandas as pd
import tiktoken

# Select the tokenizer
encoding = tiktoken.get_encoding("o200k_base")

# Read the sample sentences
df = pd.read_csv("data/sample_sentences.csv")

# Count tokens for each language
df["english_tokens"] = df["english"].apply(lambda text: len(encoding.encode(str(text))))

df["roman_urdu_tokens"] = df["roman_urdu"].apply(
    lambda text: len(encoding.encode(str(text)))
)

df["urdu_tokens"] = df["urdu"].apply(lambda text: len(encoding.encode(str(text))))

# Save the token counts in a separate CSV
df[
    [
        "sentence_no",
        "english_tokens",
        "roman_urdu_tokens",
        "urdu_tokens",
    ]
].to_csv("data/token_counts.csv", index=False, encoding="utf-8-sig")

print("Token counting completed successfully!")
print(df[["sentence_no", "english_tokens", "roman_urdu_tokens", "urdu_tokens"]])
