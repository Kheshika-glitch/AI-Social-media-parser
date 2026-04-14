from sklearn.feature_extraction.text import CountVectorizer

def extract(comments):

    vectorizer = CountVectorizer(stop_words="english", max_features=5)
    X = vectorizer.fit_transform(comments)

    topics = vectorizer.get_feature_names_out().tolist()

    return {"topics": topics}
