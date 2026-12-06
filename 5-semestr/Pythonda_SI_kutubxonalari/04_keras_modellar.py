import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras import optimizers, losses
from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split

# =========================================================
# 1. OPTIMIZATSIYA QILISH USULLARI
# =========================================================

opt_sgd = optimizers.SGD(learning_rate=0.01)
opt_adam = optimizers.Adam(learning_rate=0.001)
opt_rmsprop = optimizers.RMSprop(learning_rate=0.001)

# =========================================================
# 2. XATOLIK (LOSS) FUNKSIYALARI
# =========================================================

loss_binary = losses.BinaryCrossentropy()
loss_categorical = losses.CategoricalCrossentropy()
loss_sparse = losses.SparseCategoricalCrossentropy()
loss_mse = losses.MeanSquaredError()
loss_mae = losses.MeanAbsoluteError()

# =========================================================
# 3. MINI-BATCHLAR BILAN ISHLASH (batch_size)
# =========================================================
# batch_size model.fit() ichida ko‘rsatiladi

# =========================================================
# 4. ODDIY KERAS MODELI (layers, compile, fit)
# =========================================================

X_bin = np.random.rand(400, 2)
y_bin = (X_bin[:, 0] + X_bin[:, 1] > 1).astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X_bin, y_bin, test_size=0.2, random_state=42
)

binary_model = Sequential([
    Dense(16, activation='relu', input_shape=(2,)),
    Dense(8, activation='relu'),
    Dense(1, activation='sigmoid')
])

binary_model.compile(
    optimizer=opt_adam,
    loss='binary_crossentropy',
    metrics=['accuracy']
)

binary_model.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=32,
    validation_split=0.2
)

# =========================================================
# 5. KO‘P SINFLI KLASSIFIKATSIYA MODELI
# =========================================================

X_multi = np.random.rand(500, 4)
y_multi = np.random.randint(0, 3, size=500)
y_multi_cat = to_categorical(y_multi, num_classes=3)

multi_model = Sequential([
    Dense(32, activation='relu', input_shape=(4,)),
    Dense(16, activation='relu'),
    Dense(3, activation='softmax')
])

multi_model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

multi_model.fit(
    X_multi,
    y_multi_cat,
    epochs=30,
    batch_size=32
)

# =========================================================
# 6. REGRESSIYA MASALASI UCHUN MODEL
# =========================================================

X_reg = np.random.rand(500, 1)
y_reg = 3 * X_reg.squeeze() + 5 + np.random.randn(500)

reg_model = Sequential([
    Dense(16, activation='relu', input_shape=(1,)),
    Dense(8, activation='relu'),
    Dense(1)
])

reg_model.compile(
    optimizer='adam',
    loss='mse',
    metrics=['mae']
)

reg_model.fit(
    X_reg,
    y_reg,
    epochs=50,
    batch_size=32
)

# =========================================================
# 7. MODELLARNI BAHOLASH
# =========================================================

print("\nBinary model evaluation:")
binary_model.evaluate(X_test, y_test)

print("\nRegression model evaluation:")
reg_model.evaluate(X_reg, y_reg)
