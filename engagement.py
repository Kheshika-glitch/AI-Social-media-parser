def calculate(comments):
    
    count = len(comments)

    if count > 50:
        level = "High"
    elif count > 10:
        level = "Medium"
    else:
        level = "Low"

    return {
        "comment_count": count,
        "engagement_level": level
    }
