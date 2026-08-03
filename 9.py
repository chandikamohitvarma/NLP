import nltk
from nltk.tag import RegexpTagger

# Define regex-based POS tagging rules
patterns = [
    (r'.*ing$', 'VBG'),      # Gerund verbs
    (r'.*ed$', 'VBD'),       # Past tense verbs
    (r'.*es$', 'VBZ'),       # Third person singular verbs
    (r'.*ly$', 'RB'),        # Adverbs
    (r'.*able$', 'JJ'),      # Adjectives
    (r'.*ness$', 'NN'),      # Nouns
    (r'.*ment$', 'NN'),      # Nouns
    (r'.*s$', 'NNS'),        # Plural nouns
    (r'^(a|an|the)$', 'DT'), # Determiners
    (r'^[0-9]+$', 'CD'),     # Cardinal numbers
    (r'.*', 'NN')            # Default: Noun
]

# Create the RegexpTagger
tagger = RegexpTagger(patterns)

# Input sentence
text = "The boys are playing happily in the garden"

# Tokenize
words = text.lower().split()

# Perform POS tagging
tagged = tagger.tag(words)

# Display the result
print("Word\t\tPOS Tag")
print("-" * 25)

for word, tag in tagged:
    print(f"{word}\t\t{tag}")
