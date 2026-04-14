from transformers import pipeline

sentiment_model = pipeline("sentiment-analysis")

def analyze(comments):

    scores = []
    positives = 0

    for c in comments[:50]:
        r = sentiment_model(c)[0]
        scores.append(r["score"])
        if r["label"] == "POSITIVE":
            positives += 1

    confidence = sum(scores) / len(scores)

    return {
        "positive_percent": positives / len(comments) * 100,
        "negative_percent": 100 - (positives / len(comments) * 100),
        "confidence": confidence
    }
