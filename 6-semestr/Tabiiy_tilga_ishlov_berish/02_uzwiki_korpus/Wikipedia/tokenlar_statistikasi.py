import json
import re

FILE_PATH = "uzwiki_corpus_clean.jsonl"

token_pattern = re.compile(r"\w+", re.UNICODE)

total_tokens = 0
total_tokens2 = 0
article_count = 0
max_tokens = 0
max_tokens_id = 1
min_tokens = float("inf")
min_tokens_id = 1

with open(FILE_PATH, "r", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        tokens = token_pattern.findall(article["text"])

        tokens = [t for t in tokens if len(t)>1]

        token_count = len(tokens)

        total_tokens += token_count
        article_count += 1

        if token_count > max_tokens:
            max_tokens = token_count
            max_tokens_id = article_count

        if token_count < min_tokens:
            min_tokens = token_count
            min_tokens_id = article_count

print("=== TOKEN STATISTIKASI ===")
print("Maqolalar soni:", article_count)
print("Umumiy token:", total_tokens)
print("O‘rtacha token:", round(total_tokens / article_count, 2))
print(f"Eng katta maqola(id = {max_tokens_id}) (token): {max_tokens}")
print(f"Eng kichik maqola(id = {min_tokens_id}) (token):{min_tokens}")