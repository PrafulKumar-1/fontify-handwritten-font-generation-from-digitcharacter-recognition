import numpy as np
import tensorflow as tf
from tensorflow import keras
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

# 1. Data Generation (Synthetic Handwritten Digits)
def generate_digit(digit, font_size=28, img_size=28):
    """Generates a synthetic image of a digit using PIL."""
    img = Image.new('L', (img_size, img_size), color=255)  # White background
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype("arial.ttf", size=font_size) # Requires arial.ttf to be present. Replace with another font if needed.
    text_width, text_height = d.textsize(str(digit), font=font)
    position = ((img_size - text_width) / 2, (img_size - text_height) / 2)
    d.text(position, str(digit), fill=0, font=font)  # Black text
    return np.array(img)

num_samples = 10
digits = list(range(10))
X = np.zeros((num_samples * len(digits), 28, 28), dtype=np.uint8)
y = np.zeros(num_samples * len(digits), dtype=np.uint8)

for i, digit in enumerate(digits):
    for j in range(num_samples):
        X[i * num_samples + j] = generate_digit(digit)
        y[i * num_samples + j] = digit

# Normalize pixel values to be between 0 and 1
X = X.astype('float32') / 255.0

# 2. Model Definition (Simple CNN)
model = keras.Sequential([
    keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    keras.layers.MaxPooling2D((2, 2)),
    keras.layers.Conv2D(64, (3, 3), activation='relu'),
    keras.layers.MaxPooling2D((2, 2)),
    keras.layers.Flatten(),
    keras.layers.Dense(10, activation='softmax')  # 10 digits
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# Reshape data for CNN input
X = X.reshape(-1, 28, 28, 1)

# 3. Model Training
model.fit(X, y, epochs=2) # Reduced epochs for faster execution

# 4. Font Generation (Example - Generate a font dictionary)
def generate_font_dictionary(model, characters, img_size=28):
    """Generates a font dictionary by predicting the digit from the model."""
    font_dict = {}
    for char in characters:
        img = generate_digit(char, font_size=20, img_size=img_size)
        img = img.astype('float32') / 255.0
        img = img.reshape(1, img_size, img_size, 1)
        prediction = model.predict(img)
        predicted_digit = np.argmax(prediction)
        font_dict[char] = img  # Store the image itself, not the prediction
    return font_dict

characters_to_generate = list(range(10)) # Generate digits 0-9
font_dictionary = generate_font_dictionary(model, characters_to_generate)

# 5. Display Generated Font (Example)
def display_font(font_dictionary, num_cols=5):
    """Displays the generated font characters."""
    num_chars = len(font_dictionary)
    num_rows = (num_chars + num_cols - 1) // num_cols
    plt.figure(figsize=(10, 2 * num_rows))
    for i, (char, img) in enumerate(font_dictionary.items()):
        plt.subplot(num_rows, num_cols, i + 1)
        plt.imshow(img.reshape(28,28), cmap='gray')
        plt.title(f"Digit: {char}")
        plt.axis('off')
    plt.tight_layout()
    plt.show()

display_font(font_dictionary)