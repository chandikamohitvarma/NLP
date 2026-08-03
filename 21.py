# pip install spacy
# python -m spacy download en_core_web_sm

import spacy

nlp = spacy.load("en_core_web_sm")

text = "The intelligent student solved the difficult problem."

doc = nlp(text)

print("Noun Phrases:\n")

for np in doc.noun_chunks:
    print("Phrase :", np.text)
    print("Meaning:", np.root.text)
    print()
