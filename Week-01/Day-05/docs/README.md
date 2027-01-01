# Capstone 1 – Two Model Comparison

## Objective

Compare two open-source language models to find out which one is more suitable for AI automation tasks in small businesses.

## Models Tested

- Qwen3.5-2B
- Qwen3.5-4B

Both models were tested using the same 20 business-related questions in English, Roman Urdu, and Urdu.

## How to Run the Notebook

1. Open [Kaggle](https://www.kaggle.com/code).
2. Open the model comparison notebook from the `notebook` folder.
3. Select a GPU accelerator, preferably Tesla T4.
4. Make sure the required libraries are installed.
5. Upload or connect the 20-question CSV dataset.
6. Run all notebook cells from beginning to end.
7. Check that both models generate all 20 answers.
8. Review the generated answers and their evaluation results.

## Final Results

The comparison showed that Qwen3.5-4B achieved a total quality score of **31/40**.

| Metric                |    Qwen3.5-4B |
| --------------------- | ------------: |
| Total quality score   |         31/40 |
| English average       |        1.75/2 |
| Roman Urdu average    |        1.67/2 |
| Urdu average          |        1.17/2 |
| Average response time | 16.67 seconds |
| Peak GPU memory       |      12.71 GB |

Qwen3.5-4B was selected as the preferred model based on its overall answer quality and language performance.

## Project Contents

- `notebook/` – Model comparison notebook.
- `data/` – Business questions, generated model answers, score sheets, comparison results, and failure analysis.
- `docs/` – Recommendation, presentation, and intern feedback.
- `day5.md` – Capstone task documentation.

## Conclusion

This project helped evaluate open-source language models for small-business automation. The results showed that model quality, response speed, and GPU memory usage are important when selecting a model for real-world business applications.
