from pathlib import Path

import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "twcs.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "clean.csv"

CHUNK_SIZE = 100_000


def clean_chunk(chunk):
    """Clean one section of the dataset."""

    # Remove unnecessary spaces around message text.
    chunk["text"] = chunk["text"].str.strip()
    chunk["text"] = chunk["text"].replace("", pd.NA)

    # Convert creation dates into UTC datetime values.
    chunk["created_at"] = pd.to_datetime(
        chunk["created_at"], format="%a %b %d %H:%M:%S %z %Y", errors="raise", utc=True
    )

    # Keep IDs as nullable integers where values are missing.
    for column in ["tweet_id", "response_tweet_id", "in_response_to_tweet_id"]:
        if column == "response_tweet_id":
            # This column can contain multiple comma-separated IDs.
            # Preserve its original text representation.
            continue

        chunk[column] = pd.to_numeric(chunk[column], errors="raise").astype("Int64")

    return chunk


def main():

    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Original dataset not found: {RAW_FILE}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()

    total_rows = 0

    print("Starting dataset cleaning...\n")

    for chunk_number, chunk in enumerate(
        pd.read_csv(
            RAW_FILE,
            chunksize=CHUNK_SIZE,
            dtype={"response_tweet_id": "string", "in_response_to_tweet_id": "Int64"},
        ),
        start=1,
    ):
        cleaned_chunk = clean_chunk(chunk)

        cleaned_chunk.to_csv(
            OUTPUT_FILE,
            mode="w" if chunk_number == 1 else "a",
            header=(chunk_number == 1),
            index=False,
        )

        total_rows += len(cleaned_chunk)

        print(f"Processed {total_rows:,} records...")

    print("\nCleaning completed successfully.")
    print(f"Total records processed: {total_rows:,}")
    print(f"Cleaned file saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
