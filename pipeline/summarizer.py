import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "facebook/bart-large-cnn"

# Load once (avoid reloading per call)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

def summarize(text):
    if not text:
        return "Transcript is empty."

    # Limit input length (hackathon-safe)
    inputs = tokenizer(
        text[:2000],
        return_tensors="pt",
        truncation=True,
        max_length=1024
    )

    with torch.no_grad():
        summary_ids = model.generate(
            inputs["input_ids"],
            max_length=180,
            min_length=60,
            num_beams=4,
            early_stopping=True
        )

    return tokenizer.decode(summary_ids[0], skip_special_tokens=True)


def extract_action_items(text):
    if not text:
        return []

    lines = text.split(".")
    actions = [
        l.strip()
        for l in lines
        if "will" in l.lower()
        or "need to" in l.lower()
        or "should" in l.lower()
    ]

    return actions
