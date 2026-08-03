import nltk

# Download required resources (run only once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

text = "Natural Language Processing is an exciting field of Artificial Intelligence."

# Tokenize
words = nltk.word_tokenize(text)

# POS Tagging
tags = nltk.pos_tag(words)

print("Part-of-Speech Tags:\n")
for word, tag in tags:
    print(f"{word:15} --> {tag}")
