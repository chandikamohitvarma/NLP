import nltk
from nltk.tokenize import word_tokenize

# Run this only once if punkt is not already installed:
# nltk.download('punkt')

text = "The boys are playing football."

words = word_tokenize(text)

print("Tokens:")
for word in words:
    print(word)
