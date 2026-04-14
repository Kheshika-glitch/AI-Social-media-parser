bad_words = ["hate", "stupid", "idiot"]

def analyze(comments):

    toxic = 0

    for c in comments:
        for w in bad_words:
            if w in c.lower():
                toxic += 1
                break

    return {
        "toxicity_score": toxic / len(comments)
    }
