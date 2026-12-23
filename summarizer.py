
from transformers import pipeline

# Load the pretrained summarization model
print("Loading AI summarization model...")

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

print("Model loaded successfully!")


def summarize_text(text, max_length=130, min_length=30):
    """Generate a summary from the given text."""

    if not text or not text.strip():
        return "Error: Please enter some text."

    if len(text.split()) < 40:
        return "Error: Please enter at least 40 words."

    if max_length <= min_length:
        return "Error: Maximum length must be greater than minimum length."

    try:
        result = summarizer(
            text,
            max_length=max_length,
            min_length=min_length,
            do_sample=False,
            truncation=True
        )

        return result[0]["summary_text"]

    except Exception as error:
        return f"Summarization failed: {error}"
