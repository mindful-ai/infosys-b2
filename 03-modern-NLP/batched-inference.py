from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model=(
        "distilbert/"
        "distilbert-base-uncased-finetuned-sst-2-english"
    )
)

texts = [
    "The service was quick.",
    "My order arrived damaged.",
    "The support team solved the issue.",
    "The refund process was disappointing."
]

batch_size = 2

for start in range(0, len(texts), batch_size):
    batch = texts[start:start + batch_size]
    results = classifier(batch, batch_size=batch_size)

    for text, result in zip(batch, results):
        print(text, "=>", result)