import json
import re
from gensim.models import Word2Vec, FastText

# === 1. JSON yuklash ===
with open("uzwiki_corpus_test.json", "r", encoding="utf-8") as f:
    data = json.load(f)

documents = [article["text"] for article in data["articles"]]

def tokenize(text):
    tokens = re.findall(r"[A-Za-zА-Яа-яЁёЎўҚқҒғҲҳ’'-]+", text.lower())
    return tokens

tokenized_corpus = [tokenize(doc) for doc in documents]

print("Maqolalar soni:", len(tokenized_corpus))

w2v_model = Word2Vec(
    sentences=tokenized_corpus,
    vector_size=100,
    window=5,
    min_count=3,
    workers=4,
    sg=1
)

print("Word2Vec tayyor.")

ft_model = FastText(
    sentences=tokenized_corpus,
    vector_size=100,
    window=5,
    min_count=3,
    workers=4,
    sg=1
)

print("FastText tayyor.")

query_word = input("Kalit so'z kiriting => ")

print("\nWord2Vec natija:")
for word, score in w2v_model.wv.most_similar(query_word, topn=10):
    print(word, round(score, 2))

print("\nFastText natija:")
for word, score in ft_model.wv.most_similar(query_word, topn=10):
    print(word, round(score, 2))