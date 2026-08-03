# Transformation-Based POS Tagging (Simple Example)

# Initial POS tags (default tagging)
sentence = ["The", "dog", "is", "running", "fast"]

# Initial tags
tagged = [
    ("The", "NN"),
    ("dog", "NN"),
    ("is", "NN"),
    ("running", "NN"),
    ("fast", "NN")
]

print("Initial Tags:")
for word, tag in tagged:
    print(f"{word:10} --> {tag}")

# Transformation rules
def transform(word, tag):
    if word.lower() in ["the", "a", "an"]:
        return "DT"          # Determiner
    elif word.lower() in ["is", "am", "are", "was", "were"]:
        return "VBZ"         # Verb
    elif word.endswith("ing"):
        return "VBG"         # Gerund
    elif word.lower() == "fast":
        return "RB"          # Adverb
    else:
        return tag

# Apply transformation rules
final_tags = []

for word, tag in tagged:
    new_tag = transform(word, tag)
    final_tags.append((word, new_tag))

print("\nFinal Tags After Transformation:")
for word, tag in final_tags:
    print(f"{word:10} --> {tag}")
