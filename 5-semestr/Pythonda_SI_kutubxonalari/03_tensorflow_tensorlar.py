import tensorflow as tf

# Tensorlarni Aniqlash(O'zgaruvchilarni yaratish)

a = tf.constant(3.14)
b = tf.constant([1, 2, 3])
c = tf.constant([[1, 2], [3, 4]], dtype=tf.float32)

x = tf.Variable(2.0)
y = tf.Variable([1.0, 2.0, 3.0])

print(a)
print(b)
print(c)
print(x)
print(y, "\n")


# Tensorlarni avtomatik, random to'ldirish usullari

# Avtomatik
zeros = tf.zeros((3, 3))
ones = tf.ones((2, 4))
eye = tf.eye(3)
fill = tf.fill((2, 2), 9)

# Random
rnd_normal = tf.random.normal((2, 3))
rnd_uniform = tf.random.uniform((2, 3), minval=0, maxval=10)

print(zeros)
print(ones)
print(eye)
print(fill)
print(rnd_normal)
print(rnd_uniform, "\n")



# Tensorlar ustida matematik amallar

import tensorflow as tf

a = tf.constant([1, 2, 3])
b = tf.constant([4, 5, 6])

print(tf.add(a, b))
print(tf.subtract(a, b))
print(tf.multiply(a, b))
print(tf.divide(a, b))
print(tf.reduce_sum(a))
print(tf.reduce_mean(b), "\n")


# GradientTape obyekti bilan ishlash

x = tf.Variable(3.0)

with tf.GradientTape() as tape:
    y = x ** 2

dy_dx = tape.gradient(y, x)
print(dy_dx, "\n")


# GradientTape obyektini bir nechta o'zgaruvchi bo'yicha hisoblash

w = tf.Variable(2.0)
b = tf.Variable(1.0)
x = tf.constant(3.0)

with tf.GradientTape() as tape:
    y = w * x + b
    loss = y ** 2

dw, db = tape.gradient(loss, [w, b])
print(dw, db, "\n")


# GradientTape bilan ishlashda kelib chiqadigan xatoliklar
# import numpy as np
#
# x = tf.Variable(3.0)
# with tf.GradientTape() as tape:
#     y = np.square(x)
#
# print(tape.gradient(y, x))  # None


# GradientTape bilan chiziqli regressiya masalasini ishlash
import tensorflow as tf
import matplotlib.pyplot as plt

# Data
x = tf.random.uniform((500,), 0, 10)
noise = tf.random.normal((500,), stddev=0.7)
y = 2.5 * x + 1.0 + noise

# Parametrlar
w = tf.Variable(0.0)
b = tf.Variable(0.0)
lr = 0.01

# Oqitish
for epoch in range(300):
    with tf.GradientTape() as tape:
        y_pred = w * x + b
        loss = tf.reduce_mean((y - y_pred) ** 2)

    dw, db = tape.gradient(loss, [w, b])
    w.assign_sub(lr * dw)
    b.assign_sub(lr * db)

print("w =", w.numpy(), "b =", b.numpy())

plt.scatter(x, y, s=5)
plt.plot(x, w * x + b, color='red')
plt.show()