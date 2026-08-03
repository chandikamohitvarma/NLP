# Simple Stochastic POS Tagger using Probabilities

# Probability dictionary (Word -> Most Probable POS Tag)
prob_model = {
    "the": "DT",
    "a": "DT",
    "cat": "NN",
    "dog": "NN",
    "boy": "NN",
    "girl": "NN",
    "runs": "VBZ",
    "eats": "VBZ",
    "plays": "VBZ",
    "big": "JJ",
    "small": "JJ",
    "quickly": "RB",
    "slowly": "RB"
}

# Input sentence
sentence = "The boy plays quickly"

# Tokenize the sentence
words = sentence.lower().split()

print("Word\t\tPOS Tag")
print("-" * 25)

# Assign the most probable tag
for word in words:
    tag = prob_model.get(word, "NN")   # Default tag = NN (Noun)
    print(f"{word}\t\t{tag}")
