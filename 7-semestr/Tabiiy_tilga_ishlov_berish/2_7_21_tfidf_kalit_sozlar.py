import json
import math
import re
import csv
import os
from collections import Counter
from difflib import SequenceMatcher

JSON_FAYL = "2_7_21_topshirq.json"
TOP_N = 5
CSV_FAYL = "tfidf_natija.csv"

STEMMING = False

BIRLASHTIRISH = True
CHEGARA = 0.75
MIN_UZUNLIK = 4
MIN_PREFIKS = 4

QOSHIMCHALAR = sorted([
    "larning", "larni", "lariga", "larida", "lardan", "larga", "larda", "lari", "lar",
    "ning", "dagi", "imiz", "ingiz", "miz", "ngiz", "ni", "ga", "da", "dan", "dir", "si", "i",
    "ladi", "laydi", "adi", "di", "gan", "ish",
], key=len, reverse=True)
ISTISNOLAR = {"tarmog'i": "tarmoq", "tarmog'": "tarmoq", "tarmoq": "tarmoq"}
MIN_ILDIZ = 3


def ildiz(soz):
    """So'zning oxiridagi qo'shimchalarni birma-bir kesib, ildizga yaqin shaklni qaytaradi."""
    if soz in ISTISNOLAR:
        return ISTISNOLAR[soz]
    kesildi = True
    while kesildi:
        kesildi = False
        for q in QOSHIMCHALAR:
            if soz.endswith(q) and len(soz) - len(q) >= MIN_ILDIZ:
                soz = soz[: -len(q)]
                kesildi = True
                break
    return soz



def tokenlash(matn):
    """Kichik harfga o'tkazadi, har xil apostroflarni bitta ko'rinishga keltiradi, so'zlarga ajratadi."""
    matn = matn.lower()
    for belgi in ("’", "ʻ", "ʼ", "`", "‘"):
        matn = matn.replace(belgi, "'")
    sozlar = re.findall(r"[\w']+", matn)
    sozlar = [s.strip("'") for s in sozlar if s.strip("'")]
    return [ildiz(s) for s in sozlar] if STEMMING else sozlar


def uxshashlik(a, b):
    """Ikki so'zning o'xshashligi: 0 (butunlay boshqa) ... 1 (bir xil). difflib asosida."""
    return SequenceMatcher(None, a, b).ratio()


def guruhlash(hujjatlar, chegara=CHEGARA):
    """
    So'zlarni o'xshashligi bo'yicha guruhlaydi. Eng ko'p uchraydigan so'z guruh markazi bo'ladi,
    qolgan so'zlar o'xshashligi chegaradan yuqori bo'lgan eng yaqin markazga qo'shiladi.
    (Zanjirli birlashishning oldini olish uchun faqat markaz bilan solishtiriladi.)
    Qaytaradi: {so'z: markaz so'z}
    """
    sanoq = Counter(s for d in hujjatlar for s in d)
    tartib = sorted(sanoq, key=lambda s: (-sanoq[s], len(s), s))
    markazlar, xarita = [], {}
    for s in tartib:
        eng_markaz, eng_ball = None, 0.0
        if len(s) >= MIN_UZUNLIK:
            for m in markazlar:
                if len(m) < MIN_UZUNLIK or len(os.path.commonprefix([s, m])) < MIN_PREFIKS:
                    continue
                ball = uxshashlik(s, m)
                if ball >= chegara and ball > eng_ball:
                    eng_markaz, eng_ball = m, ball
        if eng_markaz:
            xarita[s] = eng_markaz
        else:
            markazlar.append(s)
            xarita[s] = s
    return xarita


def tf_hisobla(sozlar):
    """tf(t, d) = n_t / sum_k n_k   (so'zning hujjatdagi ulushi)"""
    sanoq = Counter(sozlar)
    jami = len(sozlar)
    return {t: n / jami for t, n in sanoq.items()}


def idf_hisobla(hujjatlar_sozlari):
    """idf(t, D) = log( |D| / |{d in D : t in d}| )   (natural logarifm)"""
    D = len(hujjatlar_sozlari)
    df = Counter()
    for sozlar in hujjatlar_sozlari:
        df.update(set(sozlar))
    return {t: math.log(D / n) for t, n in df.items()}


def main():
    with open(JSON_FAYL, encoding="utf-8") as f:
        data = json.load(f)["texts"]

    hujjatlar = [tokenlash(item["text"]) for item in data]

    if BIRLASHTIRISH:
        xarita = guruhlash(hujjatlar)
        guruhlar = {}
        for soz, markaz in xarita.items():
            guruhlar.setdefault(markaz, []).append(soz)
        print(f"Birlashtirilgan so'zlar (chegara = {CHEGARA}):")
        for markaz, a_zolar in sorted(guruhlar.items()):
            if len(a_zolar) > 1:
                print(f"  {markaz} <- {sorted(a_zolar)}")
        hujjatlar = [[xarita[s] for s in sozlar] for sozlar in hujjatlar]

    idf = idf_hisobla(hujjatlar)
    tflar = [tf_hisobla(sozlar) for sozlar in hujjatlar]


    tfidflar = [{t: tf * idf[t] for t, tf in tf_d.items()} for tf_d in tflar]


    for item, tf_d, tfidf_d in zip(data, tflar, tfidflar):
        print(f"\n=== Matn {item['id']} ({item['topic']}) ===")
        print(f"{'so`z':<18}{'TF':>8}{'IDF':>8}{'TF-IDF':>9}")
        top = sorted(tfidf_d.items(), key=lambda x: x[1], reverse=True)[:TOP_N]
        for t, w in top:
            print(f"{t:<18}{tf_d[t]:>8.4f}{idf[t]:>8.4f}{w:>9.4f}")


    lugat = sorted(idf)
    with open(CSV_FAYL, "w", newline="", encoding="utf-8") as f:
        yozuvchi = csv.writer(f)
        yozuvchi.writerow(["soz", "idf"] + [f"matn_{item['id']}" for item in data])
        for t in lugat:
            yozuvchi.writerow(
                [t, round(idf[t], 4)] + [round(w.get(t, 0.0), 4) for w in tfidflar]
            )
    print(f"\nTo'liq jadval saqlandi: {CSV_FAYL} ({len(lugat)} ta so'z)")


if __name__ == "__main__":
    main()