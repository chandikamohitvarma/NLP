from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Natural language processing is interesting",
    "Machine learning improves NLP",
    "Python is used for NLP"
]

query = ["Natural language"]

vectorizer = TfidfVectorizer()

tfidf = vectorizer.fit_transform(documents + query)

similarity = cosine_similarity(tfidf[-1], tfidf[:-1])

print("Similarity Scores:")
print(similarity)
