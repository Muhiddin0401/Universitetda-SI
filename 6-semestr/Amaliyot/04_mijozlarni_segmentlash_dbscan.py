import math
import numpy as np
import pandas as pd


def normalizatsiya(X):
    return (X - X.min()) / (X.max() - X.min())


def euklid_dis(p1, p2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


def get_neighbors(idx, data, eps):
    neighbors = []
    for i in range(len(data)):
        if euklid_dis(data[idx], data[i]) <= eps:
            neighbors.append(i)
    return neighbors


def dbscan(data, eps, min_pts):
    m = [-2] * len(data)
    cluster_id = 0

    for idx in range(len(data)):
        if m[idx] != -2:
            continue

        neighbors = get_neighbors(idx, data, eps)

        if len(neighbors) < min_pts:
            m[idx] = -1
        else:
            cluster_id += 1
            m[idx] = cluster_id

            only_neighbors = neighbors.copy()
            only_neighbors.remove(idx)

            i = 0
            while i < len(only_neighbors):
                neighbors_idx = only_neighbors[i]
                if m[neighbors_idx] == -1:
                    m[neighbors_idx] = cluster_id
                elif m[neighbors_idx] == -2:
                    m[neighbors_idx] = cluster_id
                    next_neighbors = get_neighbors(neighbors_idx, data, eps)
                    if len(next_neighbors) >= min_pts:
                        for points in next_neighbors:
                            if points not in only_neighbors:
                                only_neighbors.append(points)
                i+=1
    return m

def hisobot(m):
    unique, counts = np.unique(m, return_counts=True)

    report = dict(zip(unique, counts))

    num_cluster = unique[unique != -1]

    print(f"Klasterlar: {num_cluster}; {len(num_cluster)} ta")
    print(f"Shovqinlar (Noise): {report.get(-1, 0)} ta")
    for kluster in unique:
        if kluster != -1:
            print(f"{kluster}-klasterda {report[kluster]} ta nuqta bor")

def main():
    df = pd.read_csv("04_data.csv", index_col=0, sep="|")

    X = normalizatsiya(df).values

    eps = 0.2
    min_pts = 5
    natija = dbscan(X, eps, min_pts)
    print(natija)
    hisobot(natija)

main()
