from sklearn.feature_extraction.text import TfidfVectorizer

def tfidf_vectors(texts):
    vectorizer = TfidfVectorizer(
        max_features=5000,
        stop_words="english",
        token_pattern=r"(?u)\b\w+\b"  # allow single words, emojis filtered earlier
    )
    return vectorizer.fit_transform(texts)
