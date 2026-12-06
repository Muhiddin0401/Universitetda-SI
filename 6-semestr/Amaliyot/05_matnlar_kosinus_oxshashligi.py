import math
from collections import Counter


def lugat_yaratish(hujjatlar):
    lugat = set()
    for hujjat in hujjatlar:
        for soz in hujjat.split():
            lugat.add(soz.lower())
    return sorted(lugat)


def hujjatni_vektorga_aylantirish(hujjat, lugat):
    sozlar = hujjat.lower().split()
    jami_sozlar = len(sozlar)

    if jami_sozlar == 0:
        return [0.0] * len(lugat)

    chastotalar = Counter(sozlar)
    vektor = [chastotalar.get(soz, 0) / jami_sozlar for soz in lugat]
    return vektor


def kosinusli_okhshashlik(Du, Dv):
    """
             Σ(d_ui * d_vi)
    cos = ─────────────────────────────────────
          √Σ(d_ui)² * √Σ(d_vi)²
    """
    # Surat: d_ui * d_vi larning yig'indisi
    surat = sum(ui * vi for ui, vi in zip(Du, Dv))

    # Maxraj: ikkala vektorning uzunliklari ko'paytmasi
    uzunlik_u = math.sqrt(sum(ui ** 2 for ui in Du))
    uzunlik_v = math.sqrt(sum(vi ** 2 for vi in Dv))

    if uzunlik_u == 0 or uzunlik_v == 0:
        return 0.0  # Bo'sh hujjat holati

    return surat / (uzunlik_u * uzunlik_v)


def eng_farqli_juftlikni_topish(hujjatlar):
    lugat = lugat_yaratish(hujjatlar)
    print(f"Lug'at ({len(lugat)} so'z): {lugat}\n")

    vektorlar = []
    for i, hujjat in enumerate(hujjatlar):
        vektor = hujjatni_vektorga_aylantirish(hujjat, lugat)
        vektorlar.append(vektor)
        # print(f"D{i + 1} vektori: {[round(v, 3) for v in vektor]}")

    print()

    eng_kichik_cos = float('inf')
    eng_farqli_juftlik = None

    print("Juftliklar bo'yicha kosinusli o'xshashlik:")
    print("-" * 45)

    n = len(hujjatlar)
    for u in range(n):
        for v in range(u + 1, n):  # Har bir juftlikni bir marta tekshirish
            cos = kosinusli_okhshashlik(vektorlar[u], vektorlar[v])
            print(f"  cos(D{u + 1}, D{v + 1}) = {cos:.4f}")

            if cos < eng_kichik_cos:
                eng_kichik_cos = cos
                eng_farqli_juftlik = (u + 1, v + 1)

    return eng_farqli_juftlik, eng_kichik_cos



if __name__ == "__main__":
    hujjatlar = [
        "kitob o'qish va bilim olish foydali",
        "dasturlash va matematik hisoblash muhim",
        "kitob va o'qish bolalar uchun foydali",
        "sport va sog'lom turmush tarzi muhim",
        "matematik va fizika fanlari qiziqarli",
    ]

    print("         MATN HUJJATLARINI TAHLIL QILISH")
    print("\nHujjatlar:")
    for i, h in enumerate(hujjatlar):
        print(f"  D{i + 1}: \"{h}\"")
    print()

    juftlik, cos_qiymati = eng_farqli_juftlikni_topish(hujjatlar)

    print(f"\n✅ Natija:")
    print(f"   Eng farqli juftlik: D{juftlik[0]} va D{juftlik[1]}")
    print(f"   Kosinusli o'xshashlik: {cos_qiymati:.4f}")
    print(f"\n   (0 ga yaqin = juda farqli, 1 ga yaqin = juda o'xshash)")