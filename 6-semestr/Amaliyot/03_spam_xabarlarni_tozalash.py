import re
import pandas as pd


def matni_tozalash(matn):
    for i in range(len(matn)):
        matn[i] = matn[i].lower()

        matn[i] = re.sub(r'https?://\S+|www\.\S+|[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\/\S*', '_URL_', matn[i])

        matn[i] = re.sub(r'(?<=\d)\s+(?=\d)', '', matn[i])

        matn[i] = re.sub(r'\d+', '_NUMBER_', matn[i])

    return matn

def main():
    df = pd.read_csv("03_data.csv", index_col=0, sep="|")

    matn = df["Xabar"].values
    y = df["Sinf"].values

    matn = matni_tozalash(matn)
    print(matn)

main()