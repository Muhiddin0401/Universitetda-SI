import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs, make_moons, make_circles
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, DBSCAN
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import Perceptron
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.linear_model import LinearRegression

# =========================================================
# 1. Dataset hosil qilish (make_blobs, make_moons, make_circles)
# =========================================================

X_blobs, y_blobs = make_blobs(n_samples=300, centers=3, random_state=42)
X_moons, y_moons = make_moons(n_samples=300, noise=0.1)
X_circles, y_circles = make_circles(n_samples=300, noise=0.05)

# =========================================================
# 2. Datasetni normallashtirish (Z-score, Min-Max)
# =========================================================

# Z-score
scaler_z = StandardScaler()
X_blobs_z = scaler_z.fit_transform(X_blobs)

# Min-Max
scaler_mm = MinMaxScaler()
X_blobs_mm = scaler_mm.fit_transform(X_blobs)

# =========================================================
# 3. 2-o'lchovli datani vizualizatsiya qilish
# =========================================================

plt.scatter(X_blobs[:, 0], X_blobs[:, 1], c=y_blobs)
plt.title("Make Blobs Dataset")
plt.show()

# =========================================================
# 4. Ko'p o'lchovli datani PCA bilan 2D ga tushirish
# =========================================================

X_high = np.random.rand(300, 5)   # 5-o'lchovli data
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_high)

plt.scatter(X_pca[:, 0], X_pca[:, 1])
plt.title("PCA orqali 5D -> 2D")
plt.show()

# =========================================================
# 5. KMeans va DBSCAN orqali klasterlash + tahlil
# =========================================================

# KMeans
kmeans = KMeans(n_clusters=3)
k_labels = kmeans.fit_predict(X_blobs)

plt.scatter(X_blobs[:, 0], X_blobs[:, 1], c=k_labels)
plt.title("KMeans Clustering")
plt.show()

# DBSCAN
dbscan = DBSCAN(eps=0.3)
d_labels = dbscan.fit_predict(X_moons)

plt.scatter(X_moons[:, 0], X_moons[:, 1], c=d_labels)
plt.title("DBSCAN Clustering")
plt.show()

# =========================================================
# 6. Cross-Validation
# =========================================================

model = Perceptron()
scores = cross_val_score(model, X_blobs, y_blobs, cv=5)

print("Cross-validation natijalari:", scores)
print("O'rtacha aniqlik:", scores.mean())

# =========================================================
# 7. Perceptron modelni hold-out usuli bilan o'qitish
# =========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X_blobs, y_blobs, test_size=0.2, random_state=42
)

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# =========================================================
# 8. Klassifikatsiya aniqliklari
# =========================================================

acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred, average='macro')
rec = recall_score(y_test, y_pred, average='macro')
f1 = f1_score(y_test, y_pred, average='macro')

print("Accuracy:", acc)
print("Precision:", prec)
print("Recall:", rec)
print("F1-score:", f1)

# =========================================================
# 9. Regressiya uchun xatoliklar (MSE, RMSE, MAE, R2)
# =========================================================

# Sun'iy regressiya data
X_reg = np.random.rand(100, 1)
y_reg = 3 * X_reg.flatten() + 5 + np.random.randn(100)

reg_model = LinearRegression()
reg_model.fit(X_reg, y_reg)
y_pred_reg = reg_model.predict(X_reg)

mse = mean_squared_error(y_reg, y_pred_reg)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_reg, y_pred_reg)
r2 = r2_score(y_reg, y_pred_reg)

print("MSE:", mse)
print("RMSE:", rmse)
print("MAE:", mae)
print("R2-score:", r2)
