# Perform POS tagging in a given text file. Extract all the nouns present in the text.
# Create and print a dictionary with frequency of parts of speech present in the
# document.

import nltk
from collections import Counter
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

text = """
Sai studies Artificial Intelligence and Machine Learning at Delhi University.
"""

# Tokenize
words = word_tokenize(text)

# POS Tagging
pos_tags = nltk.pos_tag(words)

print("POS Tags:")
print(pos_tags)

# Extract nouns
nouns = [word for word, pos in pos_tags if pos.startswith('NN')]

print("\nNouns:")
print(nouns)

# Frequency of POS tags
pos_freq = Counter(tag for word, tag in pos_tags)

print("\nPOS Frequency Dictionary:")
print(dict(pos_freq))

# Output
# POS Tags:
# [('Sai', 'NNP'), ('studies', 'VBZ'), ...]

# Nouns:
# ['Sai', 'Intelligence', 'Machine', 'Learning', 'Delhi', 'University']

# POS Frequency Dictionary:
# {'NNP': 6, 'VBZ': 1, 'CC': 1, 'IN': 1}