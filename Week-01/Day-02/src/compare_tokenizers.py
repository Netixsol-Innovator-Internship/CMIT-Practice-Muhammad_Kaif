import pandas as pd
import tiktoken

# Load both tokenizers
tokenizers = {
    "o200k_base": tiktoken.get_encoding("o200k_base"),
    "cl100k_base": tiktoken.get_encoding("cl100k_base"),
}

# Datasets and their output files
datasets = {
    "sample_sentences": "data/sample_sentences.csv",
    "business_sentences": "data/business_sentences.csv",
    "spelling_comparison": "data/spelling_comparison.csv",
}

for dataset_name, input_file in datasets.items():
    df = pd.read_csv(input_file)

    # Identify text columns
    if dataset_name == "spelling_comparison":
        text_columns = ["spelling_1", "spelling_2", "spelling_3"]
    else:
        text_columns = ["english", "roman_urdu", "urdu"]

    results = df.copy()

    # Count tokens using both tokenizers
    for tokenizer_name, encoding in tokenizers.items():
        for column in text_columns:
            results[f"{column}_{tokenizer_name}"] = results[column].apply(
                lambda text: len(encoding.encode(str(text)))
            )

    # Keep the original dataset and its new token counts together
    output_file = f"data/{dataset_name}_tokenizer_comparison.csv"

    results.to_csv(output_file, index=False, encoding="utf-8-sig")

    print(f"\nCompleted: {output_file}")
    print(results)

print("\nAll tokenizer comparisons completed successfully!")
