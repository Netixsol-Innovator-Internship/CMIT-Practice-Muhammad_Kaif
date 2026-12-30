import pandas as pd

from src.clean_data import clean_chunk


def create_sample_data():
    return pd.DataFrame(
        {
            "tweet_id": [1, 2],
            "author_id": ["sprintcare", "115712"],
            "inbound": [False, True],
            "created_at": [
                "Tue Oct 31 22:10:47 +0000 2017",
                "Tue Oct 31 22:11:45 +0000 2017",
            ],
            "text": ["  Hello customer!  ", "  How can I help?  "],
            "response_tweet_id": pd.Series(["2,3", pd.NA], dtype="string"),
            "in_response_to_tweet_id": [3, None],
        }
    )


def test_tweet_ids_are_integers():
    result = clean_chunk(create_sample_data())

    assert str(result["tweet_id"].dtype) == "Int64"


def test_message_whitespace_is_removed():
    result = clean_chunk(create_sample_data())

    assert result.loc[0, "text"] == "Hello customer!"


def test_message_content_is_preserved():
    result = clean_chunk(create_sample_data())

    assert result.loc[1, "text"] == "How can I help?"


def test_missing_response_ids_are_preserved():
    result = clean_chunk(create_sample_data())

    assert pd.isna(result.loc[1, "response_tweet_id"])
    assert pd.isna(result.loc[1, "in_response_to_tweet_id"])


def test_multiple_response_ids_are_preserved():
    result = clean_chunk(create_sample_data())

    assert result.loc[0, "response_tweet_id"] == "2,3"
    assert str(result["response_tweet_id"].dtype) == "string"


def test_date_day_and_month_are_correct():
    result = clean_chunk(create_sample_data())

    date = result.loc[0, "created_at"]

    assert date.year == 2017
    assert date.month == 10
    assert date.day == 31
    assert date.hour == 22
    assert str(date.tz) == "UTC"


def test_blank_messages_are_converted_to_missing():
    sample = create_sample_data()
    sample.loc[0, "text"] = "   "

    result = clean_chunk(sample)

    assert pd.isna(result.loc[0, "text"])
