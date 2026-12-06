import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

with open("uzwiki_corpus_test.json", "r", encoding="utf-8") as f:
    data = json.load(f)

documents = [article["text"] for article in data["articles"]]
titles = [article["title"] for article in data["articles"]]

vectorizer = TfidfVectorizer(
    token_pattern=r"[A-Za-zА-Яа-яЁёЎўҚқҒғҲҳ’'-]+",
    min_df=3,
    max_df=0.8
)

X = vectorizer.fit_transform(documents)

k = 5
model = KMeans(n_clusters=k, random_state=42, n_init=50)
model.fit(X)

labels = model.labels_

clusters = {}

for idx, label in enumerate(labels):
    clusters.setdefault(label, []).append(titles[idx])

for cluster_id, cluster_titles in clusters.items():
    print(f"\n=== KLASTER {cluster_id} ===")
    for title in cluster_titles[:10]:
        print("-", title)