# Install NLTK if not already installed
# pip install nltk

from nltk.stem import PorterStemmer

# Create a Porter Stemmer object
ps = PorterStemmer()

# List of words
words = [
    "running", "runner", "runs", "studies",
    "studying", "played", "playing",
    "happiness", "better", "cats"
]

print("Original Word --> Stemmed Word\n")

# Perform stemming
for word in words:
    stem = ps.stem(word)
    print(f"{word:12} --> {stem}")
