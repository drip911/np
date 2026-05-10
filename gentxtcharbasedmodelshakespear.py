# Generate text using a character-based model using an appropriate dataset. Given a
# sequence of characters from a given data ( eg "Shakespear"), train a model to predict
# the next character in the sequence ("e").

# pip install tensorflow
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.utils import to_categorical

# Dataset
text = "Shakespeare"

# Create character mapping
chars = sorted(list(set(text)))
char_to_int = {c:i for i,c in enumerate(chars)}
int_to_char = {i:c for c,i in char_to_int.items()}

# Prepare data
X = []
y = []

seq_length = 3

for i in range(len(text)-seq_length):
    seq_in = text[i:i+seq_length]
    seq_out = text[i+seq_length]

    X.append([char_to_int[char] for char in seq_in])
    y.append(char_to_int[seq_out])

X = np.array(X)
y = to_categorical(y)

# Normalize
X = X / float(len(chars))

# Build model
model = Sequential()
model.add(LSTM(64, input_shape=(X.shape[1], X.shape[2] if len(X.shape)>2 else 1)))
model.add(Dense(y.shape[1], activation='softmax'))

model.compile(loss='categorical_crossentropy',
            optimizer='adam')

# Reshape input
X = X.reshape((X.shape[0], X.shape[1], 1))

# Train model
model.fit(X, y, epochs=100, batch_size=1)

# Predict next character
test_seq = "Sha"

pattern = [char_to_int[c] for c in test_seq]
pattern = np.array(pattern).reshape(1, seq_length, 1)
pattern = pattern / float(len(chars))

prediction = model.predict(pattern)

index = np.argmax(prediction)
result = int_to_char[index]

print("Next character prediction:", result)
