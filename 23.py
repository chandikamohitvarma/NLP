text = """
Artificial Intelligence is growing rapidly.
Machine learning is a part of Artificial Intelligence.
It helps computers learn from data.
"""

sentences = [s.strip() for s in text.split(".") if s.strip()]

keywords = set()

for sentence in sentences:
    for word in sentence.lower().split():
        keywords.add(word)

print("Number of Sentences :", len(sentences))
print("Unique Words :", len(keywords))

if len(sentences) >= 2:
    print("The text appears coherent.")
else:
    print("The text is not coherent.")
