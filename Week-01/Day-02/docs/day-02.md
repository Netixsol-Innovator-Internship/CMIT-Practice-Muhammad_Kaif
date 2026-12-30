# Day 2 - How an LLM Reads Text

## Objective

The goal of this exercise was to understand how large language models process text. We compared token counts for English, Roman Urdu, and Urdu, tested different spellings, compared two tokenizer encodings, generated next-token predictions with a pretrained language model, and estimated daily token usage for a small business.

## 1. Initial Prediction

Before running the experiments, I predicted that Roman Urdu would use the most tokens because it often uses more letters to express the same meaning.

The results showed that this prediction was correct for the general sample sentences, but not for every dataset. Token counts depend on how a tokenizer breaks text into pieces, not simply on the number of letters.

## 2. General Sentence Token Counts

I created a dataset of 10 simple sentences in English, Roman Urdu, and Urdu. I used the `o200k_base` tokenizer encoding to count the tokens and saved the results in `data/token_counts.csv`.

Language, Total tokens, Average tokens per sentence

---

English, 47, 4.7
Roman Urdu, 74, 7.4
Urdu, 65, 6.5

In this sample, Roman Urdu used the most tokens, followed by Urdu and English.

## 3. Business Sentence Token Counts

I created another dataset containing 10 sentences about a general AI automation and IT services business. The sentences were written in all three language forms and counted with `o200k_base`.

Language, Total tokens, Average tokens per sentence

---

English, 49, 4.9
Roman Urdu, 82, 8.2
Urdu, 106, 10.6

For these business sentences, Urdu used the most tokens. This shows that the token count can change depending on the words and writing style in the dataset.

## 4. Spelling Comparison

I compared three spellings for each of four words. The token counts were generated with `o200k_base`.

---

Word Spelling 1, Tokens, Spelling 2, Tokens, Spelling 3, Tokens

---

Water Water, 1, Pani, 2, Paani, 2

Good Good, 1, Acha, 2, Achha, 2

Work Work, 1, Kaam, 2, Kam, 1

Love Love, 1, Pyar, 2, Pyaar, 3

---

Different spellings can produce different token counts. A longer spelling does not always use more tokens.

## 5. Tokenizer Comparison

I compared the `o200k_base` and `cl100k_base` encodings using the same general sentences, business sentences, and spelling examples. The comparison was performed with the `tiktoken` package.

Dataset, Text type, o200k_base, cl100k_base

---

General sentences, English, 47, 47
General sentences, Roman Urdu, 74, 85
General sentences, Urdu, 65, 203
Business sentences, English, 49, 49
Business sentences, Roman Urdu, 82, 92
Business sentence,s Urdu, 106, 294
Spelling comparison, Spelling 1, 4, 4
Spelling comparison, Spelling 2, 8, 8
Spelling comparison, Spelling 3, 8, 10

The `cl100k_base` encoding produced much higher counts for the Urdu samples in this experiment. The `o200k_base` encoding was more token-efficient for these examples. These results apply to the datasets tested and should not be treated as a universal result for every text.

This task compares tokenizer encodings, not two language models generating responses.

## 6. Next-Token Predictions

For this task, I used the pretrained `distilgpt2` language model through the Hugging Face Transformers library. The script reads prompts from `data/next_word_prompts.csv`, runs the model, calculates the probability distribution for the next token, and saves the five highest-probability next-token candidates for each prompt in `data/next_word_predictions.csv`.

The prompts and top predictions were:

Prompt Rank, Predicted, token, Probability

---

Artificial intelligence can, 1, be, 20.86%
Artificial intelligence can, 2, help, 6.74%
Artificial intelligence can, 3, also, 3.19%
Artificial intelligence can, 4, make, 2.55%
Artificial intelligence can, 5, create, 2.17%
Our software helps businesses, 1, to, 9.31%
Our software helps businesses, 2, and, 5.95%
Our software helps businesses, 3, with, 4.20%
Our software helps businesses, 4, understand, 3.77%
Our software helps businesses, 5, build, 3.56%
Automation saves time by, 1, using, 3.18%
Automation saves time by, 2, making, 2.83%
Automation saves time by, 3, reducing, 2.52%
Automation saves time by, 4, creating, 2.50%
Automation saves time by, 5, saving, 1.86%

A language model predicts tokens, which are not always complete words. The table therefore records the model's actual decoded next-token candidates. The probabilities are model scores for the next token, not guarantees about the full sentence. DistilGPT2 is a small English-focused model, so these results should not be treated as representative of every modern language model or as Urdu predictions.

## 7. Daily Token Calculation

I used the average token counts from the 10 general sample sentences to estimate the input tokens for a shop receiving 200 messages per day. The calculation is automated by `src/calculate_daily_tokens.py`, which reads `data/token_counts.csv` and creates `data/daily_token_calculation.csv`.

---

Language, Average tokens per Messages per day, Estimated daily message, input tokens

---

English, 4.7, 200, 940

Roman Urdu, 7.4, 200, 1,480

Urdu, 6.5, 200, 1,300

---

These are estimates based on the small sample dataset.

## 8. Conclusion

This shows that token counts depend on the language, words, spelling, and tokenizer being used. English used fewer tokens in the general sample, while Urdu used more tokens in the business sample. The spelling test also showed that different spellings of the same word can have different token counts.

I also used a pretrained language model to generate next-token predictions and wrote Python scripts to automate the token counting, tokenizer comparison, prediction, and daily usage calculations. These experiments helped me understand how text is divided into tokens and why token usage matters when working with language models.
