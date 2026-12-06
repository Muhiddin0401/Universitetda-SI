import json
import re
from collections import Counter

FILE_PATH = "uzwiki_corpus_clean.jsonl"

token_pattern = re.compile(r"\w+", re.UNICODE)
counter = Counter()

with open(FILE_PATH, "r", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        tokens = token_pattern.findall(article["text"].lower())
        tokens = [t for t in tokens if not (t.isdigit() and len(t)==1)]
        counter.update(tokens)

total_unique = len(counter)

print("=== VOCABULARY STATISTIKASI ===")
print("Unique so‘zlar soni:", total_unique)

print("\nTop 20 eng ko‘p uchraydigan so‘zlar:")
for word, freq in counter.most_common(20):
    print(word, "→", freq)