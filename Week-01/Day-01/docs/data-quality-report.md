# TWCS Data Quality Report

## Overview

I inspected the customer support Twitter dataset to understand and find any problems before cleaning it.

## What I Found

During inspection, I found:

- No duplicate tweet IDs.
- No empty messages or invalid dates.
- No invalid inbound values.
- Some missing values in response ID columns.
- Some possible email matches and few thousands possible phone number matches.

Missing response IDs are normal in some cases because not every tweet has a related response. Email and phone matches are only possible matches, not confirmed personal information.

## Cleaning Work

I created a Python script to clean the data. It removes extra spaces, handles blank messages, converts IDs into suitable data types, and checks date values.

I processed the dataset in chunks of 100,000 records to avoid using too much memory.

The original dataset was kept unchanged, and the cleaned data was saved in `data/processed/clean.csv`.

## Testing

I created seven automated tests to check the cleaning process. I also tested an incorrect date format to make sure the tests could catch the problem.

After fixing it, all seven tests passed successfully.

## Final Result

The complete dataset was cleaned successfully. All records were processed, and the final record count was verified.

Overall, the data is now cleaner and ready for the next steps.
