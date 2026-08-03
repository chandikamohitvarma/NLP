from nltk import CFG
from nltk.parse import ChartParser

grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N
VP -> V NP
Det -> 'the'
N -> 'boy' | 'apple'
V -> 'eats'
""")

parser = ChartParser(grammar)

sentence = "the boy eats the apple".split()

for tree in parser.parse(sentence):
    print(tree)
    tree.pretty_print()
