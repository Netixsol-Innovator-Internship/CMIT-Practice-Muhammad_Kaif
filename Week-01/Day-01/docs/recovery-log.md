# Recovery Log - Day 01

## Incorrect Date Parsing Format

**Issue:**

During testing, I changed the date format in the cleaning script by swapping the day and month positions.

**Cause:**

The date format no longer matched the structure of the dates in the original dataset. This caused pandas to raise a ValueError during date parsing.

**Solution:**

I restored the correct date format:

`%a %b %d %H:%M:%S %z %Y`

**Validation:**

I ran the automated tests again after restoring the correct format. All six tests passed at that stage.

After adding the additional blank-message cleaning rule, I ran the complete test suite again. All seven tests passed successfully.

**Output:**

Automated tests help identify incorrect changes before they affect the final dataset. Testing date formats is especially important when working with real-world data.
