import bz2
import json
import re
import xml.etree.ElementTree as ET
import mwparserfromhell
from datetime import datetime

# ===== SOZLAMALAR =====
DUMP_FILE = "../02_uzwiki_korpus/Wikipedia/uzwiki-latest-pages-articles.xml.bz2"
OUTPUT_FILE = "uzwiki_corpus_test.json"

MAX_ARTICLES = 1000         # Cheklov (None qilsa hammasi)
MIN_WORD_COUNT = 50         # Minimal so‘z soni
MAX_DIGIT_RATIO = 0.30      # Juda ko‘p raqam bo‘lsa tashlash
MAX_UPPER_RATIO = 0.40      # Juda ko‘p katta harf bo‘lsa tashlash


# ===== FUNKSIYALAR =====

def detect_script(text):
    kiril = sum(1 for c in text if '\u0400' <= c <= '\u04FF')
    latin = sum(1 for c in text if 'a' <= c.lower() <= 'z')
    return "kiril" if kiril > latin else "latin"


def clean_wiki_text(text):
    wikicode = mwparserfromhell.parse(text)
    cleaned = wikicode.strip_code()

    cleaned = re.sub(r"<.*?>", "", cleaned)
    cleaned = cleaned.replace("&nbsp;", " ")
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    return cleaned


def is_valid_article(title, text):
    words = text.split()

    # 1️⃣ Minimal so‘z soni
    if len(words) < MIN_WORD_COUNT:
        return False

    # 2️⃣ Juda ko‘p raqam
    digit_ratio = sum(c.isdigit() for c in text) / max(len(text), 1)
    if digit_ratio > MAX_DIGIT_RATIO:
        return False

    # 3️⃣ Juda ko‘p katta harf (kod, jadval)
    upper_ratio = sum(c.isupper() for c in text) / max(len(text), 1)
    if upper_ratio > MAX_UPPER_RATIO:
        return False

    # 4️⃣ Ro‘yxat tipidagi sahifalar
    bad_title_patterns = [
        "List of",
        "Roʻyxat",
        "Jadval",
        "Yil",
        "Taqvim",
    ]

    if any(p.lower() in title.lower() for p in bad_title_patterns):
        return False

    # 5️⃣ Juda ko‘p maxsus belgi
    special_ratio = sum(not c.isalnum() and not c.isspace() for c in text) / max(len(text), 1)
    if special_ratio > 0.30:
        return False

    return True


# ===== PARSE =====

corpus_id = 0
articles = []

with bz2.open(DUMP_FILE, "rb") as f:
    context = ET.iterparse(f, events=("end",))

    for event, elem in context:
        if elem.tag.endswith("page"):

            if MAX_ARTICLES and corpus_id >= MAX_ARTICLES:
                break

            # Namespace
            ns = elem.find("./{*}ns")
            if ns is None or ns.text.strip() != "0":
                elem.clear()
                continue

            # Redirect
            if elem.find("./{*}redirect") is not None:
                elem.clear()
                continue

            title_elem = elem.find("./{*}title")
            revision = elem.find("./{*}revision")

            if revision is None:
                elem.clear()
                continue

            text_elem = revision.find("./{*}text")
            timestamp_elem = revision.find("./{*}timestamp")

            if text_elem is None or text_elem.text is None:
                elem.clear()
                continue

            raw_text = text_elem.text
            cleaned_text = clean_wiki_text(raw_text)

            title = title_elem.text

            if not is_valid_article(title, cleaned_text):
                elem.clear()
                continue

            corpus_id += 1

            article = {
                "corpus_id": corpus_id,
                "wiki_id": int(elem.find("./{*}id").text),
                "title": title,
                "text": cleaned_text,
                "metadata": {
                    "source": "wikipedia",
                    "genre": "encyclopedia",
                    "url": "https://uz.wikipedia.org/wiki/" + title.replace(" ", "_"),
                    "script": detect_script(cleaned_text),
                    "last_update_date": timestamp_elem.text if timestamp_elem is not None else None
                }
            }

            articles.append(article)

            if corpus_id % 1000 == 0:
                print(f"{corpus_id} maqola saqlandi...")

            elem.clear()


# ===== JSON SAQLASH =====

corpus_output = {
    "corpus_name": "Uzbek Wikipedia Clean Corpus",
    "created_at": datetime.now().isoformat(),
    "total_articles": corpus_id,
    "filters": {
        "min_word_count": MIN_WORD_COUNT,
        "max_digit_ratio": MAX_DIGIT_RATIO,
        "max_upper_ratio": MAX_UPPER_RATIO
    },
    "articles": articles
}

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    json.dump(corpus_output, out, ensure_ascii=False, indent=4)

print(f"\nTayyor. Jami {corpus_id} sifatli maqola saqlandi.")