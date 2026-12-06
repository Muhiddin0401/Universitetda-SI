"""
Masala 2.4 - Chiziqli qobiq asosida tasniflash
O'zaro kesishmaydigan l ta K_1,...,K_l sinflarga bo'lingan
E0 o'rgatuvchi to'plam asosida yangi obyektni tasniflash.
"""

import math


def evklid_masofasi(A, B):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(A, B)))


def atrofni_topish(obyekt, boshqa_sinf_obyektlari, k=3):
    masofalar = [
        (evklid_masofasi(obyekt, s), s)
        for s in boshqa_sinf_obyektlari
    ]
    masofalar.sort(key=lambda x: x[0])
    return [s for _, s in masofalar[:k]]


def qobiq_masofasi(yangi_obyekt, sinf_obyektlari, k=3):
    eng_kichik = float('inf')

    for obyekt in sinf_obyektlari:
        atrof = atrofni_topish(obyekt, sinf_obyektlari, k)

        if not atrof:
            masofa = evklid_masofasi(yangi_obyekt, obyekt)
        else:
            masofa = min(evklid_masofasi(yangi_obyekt, v) for v in atrof)

        if masofa < eng_kichik:
            eng_kichik = masofa

    return eng_kichik


def tasniflash(yangi_obyekt, E0, sinf_nomlari, k=3):
    natijalar = {}

    print(f"\nYangi obyekt: {yangi_obyekt}")
    print("-" * 45)

    for sinf in sinf_nomlari:
        masofa = qobiq_masofasi(yangi_obyekt, E0[sinf], k)
        natijalar[sinf] = masofa
        print(f"  {sinf} sinfiga qobiq masofasi: {masofa:.4f}")

    eng_yaqin_sinf = min(natijalar, key=natijalar.get)
    return eng_yaqin_sinf, natijalar


if __name__ == "__main__":

    E0 = {
        "It": [
            [1.0, 10.0], [1.2, 12.0], [0.9, 9.5], [1.1, 11.0], [1.3, 13.0],
        ],
        "Mushuk": [
            [0.5, 4.0], [0.6, 5.0], [0.4, 3.5], [0.55, 4.5], [0.65, 5.5],
        ],
        "Qush": [
            [0.2, 0.5], [0.25, 0.6], [0.15, 0.4], [0.3, 0.7], [0.22, 0.55],
        ],
    }

    sinf_nomlari = list(E0.keys())

    print("=" * 55)
    print("     CHIZIQLI QOBIQ ASOSIDA TASNIFLASH")
    print("=" * 55)
    print("\nO'rgatuvchi to'plam (E0):")
    for sinf, obyektlar in E0.items():
        print(f"  {sinf}: {len(obyektlar)} ta obyekt")

    yangi_obyektlar = [
        [1.05, 10.5],
        [0.52, 4.2],
        [0.23, 0.58],
        [0.75, 7.0],
    ]

    print("\n" + "=" * 55)
    uchun = 1
    for yangi in yangi_obyektlar:
        sinf, masofalar = tasniflash(yangi, E0, sinf_nomlari, k=3)
        print(f"\n✅ Natija: [{yangi}] → '{sinf}' sinfiga tegishli")
        print("=" * 55)
