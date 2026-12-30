import pandas as pd

datasets = {
    "General Sentences": {
        "file": "data/sample_sentences_tokenizer_comparison.csv",
        "columns": ["english", "roman_urdu", "urdu"],
    },
    "Business Sentences": {
        "file": "data/business_sentences_tokenizer_comparison.csv",
        "columns": ["english", "roman_urdu", "urdu"],
    },
    "Spelling Comparison": {
        "file": "data/spelling_comparison_tokenizer_comparison.csv",
        "columns": ["spelling_1", "spelling_2", "spelling_3"],
    },
}

results = []

for dataset_name, details in datasets.items():
    df = pd.read_csv(details["file"])

    for column in details["columns"]:
        results.append(
            {
                "dataset": dataset_name,
                "text_type": column,
                "o200k_base_total": df[f"{column}_o200k_base"].sum(),
                "cl100k_base_total": df[f"{column}_cl100k_base"].sum(),
            }
        )

summary = pd.DataFrame(results)

summary.to_csv(
    "data/tokenizer_comparison_summary.csv",
    index=False,
    encoding="utf-8-sig",
)

print("Tokenizer comparison summary:")
print(summary.to_string(index=False))
print("\nSummary CSV created successfully!")
