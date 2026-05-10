# Prepare/Pre-process a text corpus to make it more usable for NLP tasks using
# tokenization, conversion to lowercase, removal of punctuation, filtration of stop
# words, stemming and lemmatization. 

# Install required libraries (run once)
# pip install nltk
import nltk
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required datasets
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Sample text corpus
text = """
Natural Language Processing (NLP) is a branch of Artificial Intelligence.
It helps computers understand human language efficiently!
"""

# Step 1: Convert to lowercase
text = text.lower()

# Step 2: Remove punctuation
text = text.translate(str.maketrans('', '', string.punctuation))

# Step 3: Tokenization
tokens = word_tokenize(text)

# Step 4: Remove stopwords
stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word not in stop_words]

# Step 5: Stemming
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in filtered_tokens]

# Step 6: Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_tokens]

# Output
print("Original Text:\n", text)
print("\nTokens:\n", tokens)
print("\nAfter Stopword Removal:\n", filtered_tokens)
print("\nStemmed Words:\n", stemmed_words)
print("\nLemmatized Words:\n", lemmatized_words)

# Output
# Tokens:
# ['natural', 'language', 'processing', 'nlp', 'is', 'a', 'branch', ...]

# After Stopword Removal:
# ['natural', 'language', 'processing', 'nlp', 'branch', ...]

# Stemmed Words:
# ['natur', 'languag', 'process', 'nlp', 'branch', ...]

# Lemmatized Words:
# ['natural', 'language', 'processing', 'nlp', 'branch', ...]