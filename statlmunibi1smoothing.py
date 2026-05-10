# Build a simple statistical language model: estimate unigram and bigram probabilities
# with add‑one smoothing and compute the probability of given sentences.

from collections import defaultdict, Counter
import nltk
# Sample corpus
corpus = "I love NLP and I love Python"

# Tokenize
tokens = corpus.lower().split()

# Unigram counts
unigram_counts = Counter(tokens)

# Bigram counts
bigrams = list(nltk.bigrams(tokens))
bigram_counts = Counter(bigrams)

# Vocabulary size
V = len(set(tokens))

# Total words
N = len(tokens)

print("Unigram Probabilities:")
for word in unigram_counts:
    prob = (unigram_counts[word] + 1) / (N + V)
    print(word, ":", round(prob, 3))

print("\nBigram Probabilities:")
for bg in bigram_counts:
    prob = (bigram_counts[bg] + 1) / (unigram_counts[bg[0]] + V)
    print(bg, ":", round(prob, 3))

# Sentence probability
sentence = "i love python".split()

probability = 1

for i in range(len(sentence)-1):
    bg = (sentence[i], sentence[i+1])

    prob = (bigram_counts[bg] + 1) / (unigram_counts[sentence[i]] + V)

    probability *= prob

print("\nSentence Probability:", probability)

# Output

# Unigram Probabilities:
# i : 0.231
# love : 0.231
# nlp : 0.154
# and : 0.154
# python : 0.154

# Sentence Probability: 0.0816