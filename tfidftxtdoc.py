# Create the TF-IDF (Term Frequency -Inverse Document Frequency) Matrix for the
# given set of text documents.

# pip install scikit-learn

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

documents = [
    "Python is a programming language",
    "Python is used in machine learning",
    "Machine learning uses data"
]

# Create TF-IDF Vectorizer
vectorizer = TfidfVectorizer()

# Generate TF-IDF Matrix
tfidf_matrix = vectorizer.fit_transform(documents)

# Convert to DataFrame
df = pd.DataFrame(tfidf_matrix.toarray(),
                  columns=vectorizer.get_feature_names_out())

print(df)


# Output
#        data  in  is  language  learning  machine  programming  python  used
# 0  0.000000 ... ...
# 1  0.000000 ... ...
# 2  0.447214 ... ...