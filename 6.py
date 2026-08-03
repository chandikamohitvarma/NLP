import random
from collections import defaultdict

# Training text
text = """
Natural language processing is a branch of artificial intelligence.
Natural language processing helps computers understand human language.
Artificial intelligence is transforming the world.
"""

# Tokenize the text
words = text.lower().replace(".", "").split()

# Build the bigram model
bigram_model = defaultdict(list)

for i in range(len(words) - 1):
    bigram_model[words[i]].append(words[i + 1])

# Function to generate text
def generate_text(start_word, length):
    current_word = start_word.lower()
    output = [current_word]

    for _ in range(length - 1):
        if current_word not in bigram_model:
            break
        next_word = random.choice(bigram_model[current_word])
        output.append(next_word)
        current_word = next_word

    return " ".join(output)

# Generate text
start = "natural"
generated = generate_text(start, 10)

print("Generated Text:")
print(generated)
