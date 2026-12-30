# Day 03 – Running Open Source Models

## Objective

The goal of Day 3 was to load two open-source AI models, test their responses, and compare their speed and GPU memory usage.

## Models Used

- Qwen3.5-2B
- Qwen3.5-4B

Both models were tested on a Kaggle notebook using a Tesla T4 GPU with 14.56 GB of GPU memory.

## Tasks Completed

1. Loaded Qwen3.5-2B and asked a general business question.
2. Prepared 10 business questions in English, Roman Urdu, and Urdu.
3. Ran all 10 questions on Qwen3.5-2B.
4. Tested three questions with low and high temperatures.
5. Unloaded Qwen3.5-2B and loaded Qwen3.5-4B.
6. Asked the same general question and ran the same 10 business questions on Qwen3.5-4B.
7. Compared both models' speed and GPU memory usage.
8. Compared temperature settings for both models.
9. Generated a list of 10 potential business prospects in Faisalabad.
10. Introduced and fixed a Python NameError as a troubleshooting exercise.

## Model Performance Comparison

Measurement, Qwen3.5-2B, Qwen3.5-4B

Total Answers, 10, 10
Average Answer Time, 12.68 sec, 16.86 sec
Average GPU Memory, 3.09 GB, 5.40 GB

Qwen3.5-2B generated answers faster and used less GPU memory in our tests. Qwen3.5-4B took more time and memory.

## Temperature Comparison

Both models were tested using two temperature settings:

- Low Temperature: 0.2
- High Temperature: 1.0

Higher temperature produced more variation in responses, while lower temperature produced more consistent responses. The average generation times were almost unchanged.

## Troubleshooting

A NameError occurred because `model_memory_usage` was used before being defined.

The issue was fixed by defining the variable using PyTorch GPU memory allocation. The code then executed successfully and displayed 5.42 GB of current GPU memory usage.

## Business Prospects

Generated a CSV file containing 10 potential business prospects in Faisalabad with the following fields:

- No.
- Business Name
- Working Area
- Email
- Contact Number
- Address

The generated business details require independent verification before actual use.

## Conclusion

I understood how to load and run open-source language models, compare their performance, test temperature settings, and troubleshoot Python errors.

I also learned that larger models generally require more GPU memory and can take longer to generate responses and that locally running models cannot automatically verify real-world business information without access to external sources.
