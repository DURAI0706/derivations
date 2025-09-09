# Derivations

A small Python package to print **leftmost, rightmost, top-down, and bottom-up derivations** step by step from NLTK parse trees.

## Installation

Clone and install locally:

```bash
git clone https://github.com/DURAI0706/derivations.git
cd derivations
pip install .
```

## Usage

```python
from nltk import CFG
from nltk.parse import RecursiveDescentParser
from derivations import print_all_derivations

grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N
VP -> V NP
Det -> 'the'
N -> 'cat' | 'dog'
V -> 'chased' | 'saw'
""")

parser = RecursiveDescentParser(grammar)
sentence = "the cat chased the dog"

for tree in parser.parse(sentence.split()):
    tree.pretty_print()
    print_all_derivations(tree)
```

## Author

- **Duraisamy**
- 📧 durai.varshith@gmail.com
