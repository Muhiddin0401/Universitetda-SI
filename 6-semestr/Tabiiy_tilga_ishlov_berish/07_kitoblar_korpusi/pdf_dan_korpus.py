import os
import re
import json
from pdfminer.high_level import extract_text

PDF_FOLDER = "Kitoblar"

def clean_text(text):
    text = re.sub(r'\n\d+\n', '\n', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def split_sentences(text):
    return [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]

def tokenize(sentence):
    return re.findall(r"[A-Za-zА-Яа-яЁёЎўҚқҒғҲҳ’'-]+", sentence.lower())

total_tokens = 0

for filename in os.listdir(PDF_FOLDER):
    if filename.endswith(".pdf"):
        path = os.path.join(PDF_FOLDER, filename)
        text = extract_text(path)
        text = clean_text(text)

        book_tokens = 0
        sentences = split_sentences(text)

        for s in sentences:
            tokens = tokenize(s)
            book_tokens += len(tokens)

        total_tokens += book_tokens

        print(f"{filename} -> tokenlar: {book_tokens}")

print(f"\nUmumiy tokenlar soni: {total_tokens}")