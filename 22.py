# Simple Pronoun Resolution

text = "John went to school. He was happy."

sentences = text.split(".")

reference = ""

for sentence in sentences:
    words = sentence.strip().split()

    if len(words) == 0:
        continue

    if words[0] not in ["He", "She", "It", "They"]:
        reference = words[0]
        print(sentence)

    else:
        sentence = sentence.replace("He", reference)
        print(sentence)
