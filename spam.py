def detect(comments):
    
    spam_count = 0

    for c in comments:
        if "subscribe" in c.lower() or "http" in c.lower():
            spam_count += 1

    return {
        "spam_ratio": spam_count / len(comments)
    }
