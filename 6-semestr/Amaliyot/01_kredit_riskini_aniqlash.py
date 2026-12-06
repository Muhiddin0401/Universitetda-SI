import numpy as np
import pandas as pd


def normalizatsiya(X):
    X_nor = (X - X.min()) / (X.max() - X.min())
    return X_nor


def ajratish(X, Y):
    chegara = int(len(Y) * 0.8)
    return X[:chegara], X[chegara:], Y[:chegara], Y[chegara:]


def sigmoid_z(z):
    return 1 / (1 + np.e ** (-z))


def model_train(X, Y, learning_rate=0.1, epochs=777):
    xususiyat_soni = X.shape[1]
    w = np.zeros(xususiyat_soni, dtype=float)
    b = 0.0
    m = len(Y)

    for epoch in range(epochs):
        dw = np.zeros(xususiyat_soni, dtype=float)
        db = 0.0

        for i in range(m):
            z = w[0] * X[i][0] + w[1] * X[i][1] + w[2] * X[i][2] + w[3] * X[i][3] + b

            z_extimollik = sigmoid_z(z)

            error = z_extimollik - Y[i]

            dw[0] += error * X[i][0]
            dw[1] += error * X[i][1]
            dw[2] += error * X[i][2]
            dw[3] += error * X[i][3]
            db += error

        w[0] -= learning_rate * (dw[0] / m)
        w[1] -= learning_rate * (dw[1] / m)
        w[2] -= learning_rate * (dw[2] / m)
        w[3] -= learning_rate * (dw[3] / m)
        b -= learning_rate * (db / m)

    return w, b


def baholash(X_test, Y_test, w, b):
    for i in range(len(Y_test)):
        z = w[0] * X_test[i][0] + w[1] * X_test[i][1] + w[2] * X_test[i][2] + w[3] * X_test[i][3] + b

        bashorat = sigmoid_z(z)

        if bashorat >= 0.5:
            qaror = 1
            risk = (1-bashorat) * 100
            print(f"{i + 1}-raqamli mijoz. Kredit BERILSIN! (Risk: {risk:.1f}%) <> Haqiqiy: {Y_test[i]} <> {"Bashorat to'g'ri" if qaror==Y_test[i] else "Bashorat noto'g'ri"}")
        else:
            qaror = 0
            risk = (1-bashorat) * 100
            print(f"{i + 1}-raqamli mijoz. Kredit RAD ETILSIN! (Risk: {risk:.1f}%) <> Haqiqiy: {Y_test[i]} <> {"Bashorat to'g'ri" if qaror==Y_test[i] else "Bashorat noto'g'ri"}")


def main():
    df = pd.read_csv("01_data.csv", sep="|", index_col=0)

    df["Kredit tarixi"] = df["Kredit tarixi"].map({"Yaxshi": 1, "Yomon": 0})

    X = df[["Yosh", "Daromad", "Kredit summasi", "Kredit tarixi"]]
    Y = df["Natija"]

    X = normalizatsiya(X).values
    Y = Y.values

    X_train, X_test, Y_train, Y_test = ajratish(X, Y)

    w, b = model_train(X_train, Y_train)

    baholash(X_test, Y_test, w, b)


main()
