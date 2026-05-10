# List the most common words (with their frequency) in a given text excluding
# stopwords. 

import nltk
from collections import Counter
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

nltk.download('punkt')
nltk.download('stopwords')

text = """
Python is easy to learn. Python is powerful and Python is widely used in NLP.
"""

# Convert to lowercase
text = text.lower()

# Remove punctuation
text = text.translate(str.maketrans('', '', string.punctuation))

# Tokenize
words = word_tokenize(text)

# Remove stopwords
stop_words = set(stopwords.words('english'))
filtered_words = [word for word in words if word not in stop_words]

# Count frequency
word_freq = Counter(filtered_words)

# Display most common words
print("Most Common Words:")
for word, freq in word_freq.most_common():
    print(word, ":", freq)
    
# Output
# Most Common Words:
# python : 3
# easy : 1
# learn : 1
# powerful : 1
# widely : 1
# used : 1
# nlp : 1