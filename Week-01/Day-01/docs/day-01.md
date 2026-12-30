# Day 01 - Data Cleaning and Quality Inspection

## Objective

The objective of this task was to set up the Python environment, inspect a real-world dataset, identify data quality issues, clean the data and validate the cleaning process using automated tests.

## Dataset

Dataset: Customer Support on Twitter (TWCS)

Source: https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter

Original file: data/raw/twcs.csv

Cleaned file: data/processed/clean.csv

## Work Completed

1. Set up a Python virtual environment.
2. Installed the required Python libraries.
3. Inspected the original dataset using Python and pandas.
4. Checked missing values, duplicate tweet IDs, empty messages, invalid dates and invalid inbound values.
5. Identified possible email and phone number patterns without changing the original message content.
6. Created a cleaning script that processes the dataset in chunks.
7. Trimmed unnecessary whitespace from messages.
8. Converted blank messages into missing values.
9. Corrected and tested the date parsing format.
10. Created automated tests using pytest.
11. Regenerated the cleaned dataset and verified its record count.

## Testing Results

Total tests: 7

Passed: 7

Failed: 0

The tests covered data types, message whitespace, message content, missing response IDs, multiple response IDs, date conversion and blank message handling.

## Final Result

The cleaning script successfully processed all records.

The cleaned dataset contains the expected number of records, and all seven automated tests passed.

The original dataset remains unchanged.

## Kaggle GPU Verification

I created a Kaggle notebook named GPU Verification and enabled GPU acceleration.

I verified GPU availability using PyTorch. CUDA was available, and Kaggle provided two NVIDIA Tesla T4 GPUs.

I then performed a GPU performance test using large matrix multiplication operations.

The test used 8192 x 8192 matrices and performed 20 iterations on each GPU.

Results:

- Both GPU calculations returned valid results.
- Both GPU tests completed successfully.
