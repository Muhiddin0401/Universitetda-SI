import bz2
import json
import re
import xml.etree.ElementTree as ET
import mwparserfromhell

# === SOZLAMALAR ===
DUMP_FILE = "uzwiki-latest-pages-articles.xml.bz2"
OUTPUT_FILE = "uzwiki_corpus_clean.jsonl"
MIN_TEXT_LENGTH = 200  # juda qisqa maqolalarni tashlash

# === FUNKSIYALAR ===

def detect_script(text):
    kiril_count = 0
    latin_count = 0

    for c in text:
        if '\u0400' <= c <= '\u04FF':
            kiril_count += 1
        elif ('a' <= c.lower() <= 'z'):
            latin_count += 1

    if kiril_count > latin_count:
        return "kiril"
    else:
        return "latin"


def clean_wiki_text(text):
    wikicode = mwparserfromhell.parse(text)
    cleaned = wikicode.strip_code()

    # HTML taglarni olib tashlash
    cleaned = re.sub(r"<.*?>", "", cleaned)

    # HTML entity
    cleaned = cleaned.replace("&nbsp;", " ")

    # Ko‘p bo‘sh joylarni normallashtirish
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    return cleaned


# === PARSE BOSHLANISHI ===

corpus_id = 0

with bz2.open(DUMP_FILE, "rb") as f, open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    context = ET.iterparse(f, events=("end",))

    for event, elem in context:
        if elem.tag.endswith("page"):

            # Namespace tekshirish
            ns = elem.find("./{*}ns")
            if ns is None or ns.text.strip() != "0":
                elem.clear()
                continue

            # Redirectlarni tashlash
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

            # Juda qisqa maqolalarni tashlash
            if len(cleaned_text) < MIN_TEXT_LENGTH:
                elem.clear()
                continue

            corpus_id += 1

            title = title_elem.text
            timestamp = timestamp_elem.text if timestamp_elem is not None else None

            article = {
                "corpus_id": corpus_id,           # <<< yangi tartib ID
                "wiki_id": int(elem.find("./{*}id").text),
                "source": "wikipedia",
                "title": title,
                "text": cleaned_text,
                "url": "https://uz.wikipedia.org/wiki/" + title.replace(" ", "_"),
                "genre": "encyclopedia",
                "script": detect_script(cleaned_text),
                "create_date": None,
                "last_update_date": timestamp
            }

            # JSONL format — har maqola 1 qatorda
            out.write(json.dumps(article, ensure_ascii=False) + "\n")

            if corpus_id % 1000 == 0:
                print(f"{corpus_id} maqola yozildi...")

            elem.clear()

print(f"Tayyor. Jami {corpus_id} maqola saqlandi.")
