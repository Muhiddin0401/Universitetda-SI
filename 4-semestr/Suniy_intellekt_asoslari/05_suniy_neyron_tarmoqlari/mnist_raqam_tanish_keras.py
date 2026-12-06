import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.utils import to_categorical

# 1. Ma'lumotlarni yuklash
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# 2. Ma'lumotlarni normalizatsiya qilish (0-255 → 0-1)
x_train = x_train / 255.0
x_test = x_test / 255.0

# 3. Label (raqamlar) ni one-hot encoding qilish
y_train = to_categorical(y_train)
y_test = to_categorical(y_test)

# 4. Model yaratish
model = Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation='relu'),
    Dense(10, activation='softmax')  # 10 ta sinf (0 dan 9 gacha)
])

# 5. Modelni kompilatsiya qilish
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# 6. Modelni o‘qitish
model.fit(x_train, y_train, epochs=3, batch_size=32, validation_split=0.1)

# 7. Modelni sinab ko‘rish
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
print(f"\n📊 Test aniqligi: {test_acc * 100:.2f}%")

# 8. Bashorat qilish
predictions = model.predict(x_test)

# 9. 5 ta tasodifiy test rasmini ko‘rsatish
for i in range(5):
    index = np.random.randint(0, len(x_test))
    plt.figure()
    plt.imshow(x_test[index], cmap="gray")
    plt.title(f"Model bashorati: {np.argmax(predictions[index])}")
    plt.axis("off")
    plt.show()
