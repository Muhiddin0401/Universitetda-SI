import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

def flatten(matrix):
    return [x for row in matrix for x in row]

# 5x5 matritsani qulay kiritish
def input_matrix():
    print("5x5 matritsani kiriting. Har bir qatorda 5 ta 0 yoki 1 bo‘lsin (masalan: 0 1 1 0 1):")
    matrix = []
    for i in range(5):
        while True:
            row = input(f"{i+1}-qatordagi 5 ta sonni kiriting: ").strip().split()
            if len(row) == 5 and all(c in ('0', '1') for c in row):
                matrix.append([int(c) for c in row])
                break
            else:
                print("❌ Noto‘g‘ri kiritildi. Iltimos, faqat 0 va 1 dan iborat 5 ta son kiriting.")
    return matrix

# Trening ma'lumotlari
training_data = [
    # 0
    ([[0,1,1,1,0],
      [1,0,0,0,1],
      [1,0,0,0,1],
      [1,0,0,0,1],
      [0,1,1,1,0]], 0),
    # 1
    ([[0,0,1,0,0],
      [0,1,1,0,0],
      [1,0,1,0,0],
      [0,0,1,0,0],
      [1,1,1,1,1]], 1),
    # 2
    ([[0,1,1,1,0],
      [0,0,0,0,1],
      [0,0,1,1,0],
      [0,1,0,0,0],
      [1,1,1,1,1]], 0),
    # 3
    ([[1,1,1,1,0],
      [0,0,0,0,1],
      [0,0,1,1,0],
      [0,0,0,0,1],
      [1,1,1,1,0]], 1),
    # 4
    ([[1,0,0,1,0],
      [1,0,0,1,0],
      [1,1,1,1,1],
      [0,0,0,1,0],
      [0,0,0,1,0]], 0),
    # 5
    ([[1,1,1,1,1],
      [1,0,0,0,0],
      [1,1,1,1,0],
      [0,0,0,0,1],
      [1,1,1,1,0]], 1),
    # 6
    ([[0,1,1,1,0],
      [1,0,0,0,0],
      [1,1,1,1,0],
      [1,0,0,0,1],
      [0,1,1,1,0]], 0),
    # 7
    ([[1,1,1,1,1],
      [0,0,0,0,1],
      [0,0,0,1,0],
      [0,0,1,0,0],
      [0,1,0,0,0]], 1),
    # 8
    ([[0,1,1,1,0],
      [1,0,0,0,1],
      [0,1,1,1,0],
      [1,0,0,0,1],
      [0,1,1,1,0]], 0),
    # 9
    ([[0,1,1,1,0],
      [1,0,0,0,1],
      [0,1,1,1,1],
      [0,0,0,0,1],
      [0,1,1,1,0]], 1),
]

input_size = 25
hidden_size = 10
output_size = 1
lr = 0.1

# Boshlang‘ich og‘irliklar
w1 = [[0.5 for _ in range(input_size)] for _ in range(hidden_size)]
w2 = [0.5 for _ in range(hidden_size)]

# O‘qitish
for epoch in range(1000):
    for data, label in training_data:
        inputs = flatten(data)

        hidden_inputs = []
        for j in range(hidden_size):
            sum_h = sum([inputs[i] * w1[j][i] for i in range(input_size)])
            hidden_inputs.append(sigmoid(sum_h))

        output_sum = sum([hidden_inputs[j] * w2[j] for j in range(hidden_size)])
        output = sigmoid(output_sum)

        error = label - output
        d_output = error * sigmoid_derivative(output)

        for j in range(hidden_size):
            w2[j] += lr * d_output * hidden_inputs[j]

        for j in range(hidden_size):
            d_hidden = d_output * w2[j] * sigmoid_derivative(hidden_inputs[j])
            for i in range(input_size):
                w1[j][i] += lr * d_hidden * inputs[i]

# ✅ Foydalanuvchidan kiritish
test_matrix = input_matrix()
inputs = flatten(test_matrix)

# Hisoblash
hidden_inputs = []
for j in range(hidden_size):
    sum_h = sum([inputs[i] * w1[j][i] for i in range(input_size)])
    hidden_inputs.append(sigmoid(sum_h))

output_sum = sum([hidden_inputs[j] * w2[j] for j in range(hidden_size)])
output = sigmoid(output_sum)

print("\n❓ Natija:")
print("➡️ Bu raqam:", "Toq" if output >= 0.5 else "Juft")
