import numpy as np

kalit_sozlar = ["bepul", "yutib", "pul", "bos", "taklif", "ofis", "uchrashuv", "majlis"]

def feature_olish(matn):
    matn = matn.lower()
    feature = []
    for soz in kalit_sozlar:
        feature.append(1 if soz in matn else 0)
    return np.array(feature)

xatlar = [
    "Bepul pul yutib oling hoziroq",
    "Cheklangan taklif havolani bos",
    "Ertaga ofisda yig'ilish bor",
    "Loyiha topshirish muddati yaqin",
    "Siz pul yutib oldingiz",
    "Keling ertaga tushlik qilamiz"
]

yorliqlar = np.array([
    1,
    1,
    0,
    0,
    1,
    0
])

X = np.array([feature_olish(x) for x in xatlar])

class Perseptron:

    def __init__(self, lr=0.1, epoch=10):
        self.lr = lr
        self.epoch = epoch

    def fit(self, X, y):
        self.vaznlar = np.zeros(X.shape[1])
        self.bias = 0

        for _ in range(self.epoch):
            for xi, target in zip(X, y):

                qiymat = np.dot(xi, self.vaznlar) + self.bias
                bashorat = 1 if qiymat >= 0 else 0

                yangilash = self.lr * (target - bashorat)

                self.vaznlar += yangilash * xi
                self.bias += yangilash

    def predict(self, X):
        qiymat = np.dot(X, self.vaznlar) + self.bias
        return 1 if qiymat >= 0 else 0


model = Perseptron()
model.fit(X, yorliqlar)

test_xat = "ofis bor pul fgfgf olish hhgfhgfh"
feature = feature_olish(test_xat)

natija = model.predict(feature)

print("Xat:", test_xat)
print("Spam:", natija)