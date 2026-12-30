import pandas as pd
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = "distilgpt2"
TOP_K = 5

# Load the input prompts
prompts_df = pd.read_csv("data/next_word_prompts.csv")

print("Loading tokenizer and language model...")
print("The first run may take some time while the model downloads.")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

model.eval()

results = []

print("\nGenerating next-token predictions...\n")

for _, row in prompts_df.iterrows():
    prompt = row["prompt"]

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        logits = model(**inputs).logits[0, -1, :]
        probabilities = torch.softmax(logits, dim=-1)

        top_probabilities, top_token_ids = torch.topk(probabilities, TOP_K)

    for rank, (token_id, probability) in enumerate(
        zip(top_token_ids.tolist(), top_probabilities.tolist()), start=1
    ):
        predicted_token = tokenizer.decode([token_id])

        results.append(
            {
                "prompt": prompt,
                "rank": rank,
                "predicted_token": predicted_token,
                "probability": probability,
            }
        )

# Save predictions separately from the input prompts
predictions_df = pd.DataFrame(results)

predictions_df.to_csv("data/next_word_predictions.csv", index=False)

print("Next-token predictions:")
print(predictions_df.to_string(index=False))

print("\nPredictions saved to data/next_word_predictions.csv")
