import numpy as np
data = np.loadtxt("nuqtalar.txt")
X, Y = np.array(data[data[:,-1]==1][:,:-1]), np.array(data[data[:, -1]!=1][:,:-1])
qobiq = []
for x in X: qobiq.append(tuple(X[np.argmin(np.linalg.norm(X - Y[np.argmin(np.linalg.norm(Y - x, axis=1))], axis=1))]))
for y in Y: qobiq.append(tuple(Y[np.argmin(np.linalg.norm(Y - X[np.argmin(np.linalg.norm(X - y, axis=1))], axis=1))]))
print("Qobiq nuqtalar:\n", np.unique(qobiq, axis=0))