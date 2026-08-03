class MorphologicalFSM:
    def __init__(self):
        self.vowels = "aeiou"

    def generate_plural(self, noun):
        # Rule 1: Ends with s, x, z, sh, ch
        if noun.endswith(("s", "x", "z", "sh", "ch")):
            return noun + "es"

        # Rule 2: Ends with consonant + y
        elif noun.endswith("y") and len(noun) > 1 and noun[-2].lower() not in self.vowels:
            return noun[:-1] + "ies"

        # Rule 3: Default rule
        else:
            return noun + "s"


# Main Program
fsm = MorphologicalFSM()

words = ["cat", "dog", "bus", "box", "church", "baby", "toy", "wish"]

print("Plural Form Generation using Finite-State Machine\n")

for word in words:
    print(f"{word}  →  {fsm.generate_plural(word)}")
