import re
import sqlite3
import tempfile
from pathlib import Path

import pandas as pd

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "raw" / "twcs.csv"

CHUNK_SIZE = 100_000


def inspect_dataset():

    if not RAW_FILE.exists():
        print("Dataset file not found.")
        return

    # Create a temporary database for duplicate checking
    with tempfile.TemporaryDirectory() as temp_dir:
        db_path = Path(temp_dir) / "tweet_ids.db"
        connection = sqlite3.connect(db_path)

        connection.execute("CREATE TABLE tweet_ids (id INTEGER PRIMARY KEY)")

        total_rows = 0
        missing_values = {}
        duplicate_ids = 0
        empty_messages = 0
        whitespace_messages = 0
        invalid_dates = 0
        invalid_inbound = 0
        invalid_response_ids = 0
        email_matches = 0
        phone_matches = 0

        print("Starting detailed inspection...\n")

        for chunk in pd.read_csv(RAW_FILE, chunksize=CHUNK_SIZE):
            total_rows += len(chunk)

            # Count missing values
            for column in chunk.columns:
                missing_values[column] = missing_values.get(column, 0) + int(
                    chunk[column].isna().sum()
                )

            # Check duplicate tweet IDs across all chunks
            ids = [(int(value),) for value in chunk["tweet_id"].dropna()]

            before = connection.total_changes

            connection.executemany("INSERT OR IGNORE INTO tweet_ids VALUES (?)", ids)

            duplicate_ids += len(ids) - (connection.total_changes - before)

            # Check empty and whitespace-only messages
            messages = chunk["text"].fillna("").astype(str)

            empty_messages += int(messages.eq("").sum())

            whitespace_messages += int(
                (messages.ne("") & messages.str.strip().eq("")).sum()
            )

            # Check invalid dates
            dates = pd.to_datetime(
                chunk["created_at"],
                format="%a %b %d %H:%M:%S %z %Y",
                errors="coerce",
                utc=True,
            )

            invalid_dates += int(dates.isna().sum())

            # Check invalid inbound values
            invalid_inbound += int((~chunk["inbound"].isin([True, False])).sum())

            # Check malformed response IDs
            response_ids = chunk["response_tweet_id"].dropna()

            for value in response_ids:
                parts = str(value).split(",")

                if any(not part.strip().isdigit() for part in parts):
                    invalid_response_ids += 1

            # Look for possible email addresses
            email_matches += int(
                messages.str.contains(
                    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", regex=True
                ).sum()
            )

            # Look for possible phone numbers
            phone_matches += int(
                messages.str.contains(
                    r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)", regex=True
                ).sum()
            )

            print(f"Inspected {total_rows:,} records...")

        connection.close()

        # Display final results
        print("\n" + "=" * 55)
        print("DETAILED DATA QUALITY REPORT")
        print("=" * 55)

        print(f"\nTotal records: {total_rows:,}")

        print("\nMissing values:")
        for column, count in missing_values.items():
            print(f"{column}: {count:,}")

        print(f"\nDuplicate tweet IDs: {duplicate_ids:,}")
        print(f"Empty messages: {empty_messages:,}")
        print(f"Whitespace-only messages: {whitespace_messages:,}")
        print(f"Invalid dates: {invalid_dates:,}")
        print(f"Invalid inbound values: {invalid_inbound:,}")
        print(f"Malformed response ID records: {invalid_response_ids:,}")

        print("\nPossible privacy matches:")
        print(f"Email-like messages: {email_matches:,}")
        print(f"Phone-like messages: {phone_matches:,}")

        print("\nInspection completed successfully.")


if __name__ == "__main__":
    inspect_dataset()
