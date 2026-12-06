from time import sleep

import numpy as np
import pandas as pd


def normalizatsiya(X):
    return (X - X.min()) / (X.max() - X.min())


def ajratish(X, Y):
    chegara = int(len(Y) * 0.8)
    return X[:chegara], X[chegara:], Y[:chegara], Y[chegara:]


def modul_train(X_train, Y_train, learning_rate=0.1, epochs=7777):
    n_xususuiyat = X_train.shape[1]
    w = np.zeros(n_xususuiyat)
    b = 0.0
    m = len(Y_train)

    for epoch in range(1, epochs):
        dw = np.zeros(n_xususuiyat)
        db = 0.0

        total_error = 0
        for i in range(m):
            y = np.dot(w, X_train[i]) + b

            error = (y - Y_train[i])
            total_error += error ** 2

            dw = np.add(dw, error * X_train[i])
            db += error

        w = np.add(w, -(learning_rate * (2 * dw / m)))
        b -= learning_rate * (2*db / m)

        if epoch % 777 == 0:
            mse = total_error / m
            print(f"{epoch}-sikl: MSE: {mse:.3f}")
            sleep(1)

    print("O'qitish yakunlandi. Aniqlangan qiymatlar:")
    print(f"w => {w}")
    print(f"b => {b}")
    sleep(2)
    return w, b

def modul_test(X_test, Y_test, w, b):
    print("Test qilingan talabalar bahosi bashorati:")
    for i in range(len(Y_test)):
        y_bash = np.dot(w, X_test[i]) + b
        print(f"{i}-talaba uchun:")
        print(f"Bashorat qilingan yakuniy baho => {y_bash:.1f}", f"Asl baho => {Y_test[i]}")


def main():
    df = pd.read_csv("02_data.csv", index_col=0, sep="|")

    X = normalizatsiya(df[["Davomat","Mustaqil_ish","Oraliq"]]).values
    Y = df["Yakuniy"].values

    X_train, X_test, Y_train, Y_test = ajratish(X, Y)

    w, b = modul_train(X_train, Y_train)

    modul_test(X_test, Y_test, w, b)

main()