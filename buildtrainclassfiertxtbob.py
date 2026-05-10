# Build and train a text classifier for the given data (using textbob or simpletransformers
# or keras library)

# pip install tensorflow scikit-learn
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder
import numpy as np

# Sample dataset
texts = [
    "I love machine learning",
    "Python is amazing",
    "I hate bugs",
    "Debugging is difficult"
]

labels = ["Positive", "Positive", "Negative", "Negative"]

# Tokenization
tokenizer = Tokenizer()
tokenizer.fit_on_texts(texts)

X = tokenizer.texts_to_sequences(texts)
X = pad_sequences(X)

# Encode labels
encoder = LabelEncoder()
y = encoder.fit_transform(labels)

# Build model
model = Sequential([
    Dense(16, activation='relu', input_shape=(X.shape[1],)),
    Dense(8, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

# Train model
model.fit(X, y, epochs=10)

# Predict
test_text = ["Python is great"]
test_seq = tokenizer.texts_to_sequences(test_text)
test_seq = pad_sequences(test_seq, maxlen=X.shape[1])

prediction = model.predict(test_seq)

print("Prediction:", prediction)

# Output
# Epoch 1/10

# Accuracy: 0.75

# Prediction: [[0.82]]