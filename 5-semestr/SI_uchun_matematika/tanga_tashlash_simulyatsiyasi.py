import random
import matplotlib.pyplot as plt

n = 10000

# gerb => 1; pul => 0
holatlar = []
gerb_ulushi = []
gerb_soni = 0

for i in range(1, n+1):
    holat = random.randint(0, 1)
    holatlar.append(holat)
    gerb_soni += holat
    gerb_ulushi.append(gerb_soni/i)

print("Umumiy tashlashlar soni:", n)
print("Gerb tushishlar soni:", gerb_soni)
print("Gerb tushish foizi:", round(gerb_soni/n,4))


plt.plot(range(1,n+1), gerb_ulushi)
plt.axhline(0.5, color = "red", linestyle="--", label = "Nazariy extimol: 0.5")
plt.title("10000 marta tanga tashlash natijasi")
plt.xlabel("Tashlashlar soni")
plt.ylabel("Gerblar ulushi")
plt.legend()
plt.show()
