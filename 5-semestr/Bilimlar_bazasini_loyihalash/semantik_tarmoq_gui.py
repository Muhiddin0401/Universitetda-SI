import json
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# JSON faylni yuklash
fayl_nomi = "sematik.json"

try:
    with open(fayl_nomi, "r", encoding="utf-8") as fayl:
        malumotlar = json.load(fayl)

    tugun_lugat = {qator["node"]: qator for qator in malumotlar}
    barcha_tugunlar = sorted(tugun_lugat.keys())

except Exception as xato:
    messagebox.showerror("Xatolik", f"Faylni yuklashda xatolik: {xato}")
    tugun_lugat = {}
    barcha_tugunlar = []
    exit()


# ========================
# FUNKSIYALAR
# ========================
def barcha_munosabatlarni_topish(tugun_nomi, korilgan=None, mavjud_turlar=None):

    """
    Berilgan tugun va uning ota tugunlaridan barcha relationlarni
    meros qilib yig'adi.
    Natija: [
        {"tugun": "...", "relation": "...", "target": "..."},
        ...
    ]
    """
    if korilgan is None:
        korilgan = set()
    if mavjud_turlar is None:
        mavjud_turlar = set()

    if tugun_nomi in korilgan:
        return []

    korilgan.add(tugun_nomi)

    tugun_qatori = tugun_lugat.get(tugun_nomi)
    if not tugun_qatori:
        return []

    umumiy_munosabatlar = []

    # Joriy tugunning munosabatlari
    for mun in tugun_qatori.get("relations", []):
        tur = mun["relation"]
        qiymat = mun["target"]

        if tur not in mavjud_turlar:
            umumiy_munosabatlar.append({
                "tugun": tugun_nomi,
                "relation": tur,
                "target": qiymat
            })
            mavjud_turlar.add(tur)

    # "bu" bo'lsa — ota tugundan meros olish
    for mun in tugun_qatori.get("relations", []):
        if mun["relation"] == "bu":
            ota_tugun = mun["target"]

            ota_munosabatlar = barcha_munosabatlarni_topish(
                ota_tugun, korilgan, mavjud_turlar
            )

            # Ota tugunning natijalarini joriy tugun nomiga moslash
            for m in ota_munosabatlar:
                if m["tugun"] == ota_tugun:
                    umumiy_munosabatlar.append({
                        "tugun": tugun_nomi,
                        "relation": m["relation"],
                        "target": m["target"]
                    })

    return umumiy_munosabatlar


def tugun_tanlanganda(event=None):
    """Tugun tanlanganida predikatlar ro‘yxatini merosiy tarzda yangilash"""
    tugun = combo_tugun.get()

    if not tugun or tugun not in tugun_lugat:
        combo_predikat['values'] = []
        combo_predikat.set("")
        return

    # Barcha (merosiy) munosabatlarni tuzilmali ko‘rinishda olish
    barcha_munosabatlar = barcha_munosabatlarni_topish(tugun)

    # Faqat relation turlarini ajratish
    predikat_turlari = sorted({m["relation"] for m in barcha_munosabatlar})

    combo_predikat['values'] = predikat_turlari
    combo_predikat.set("")



def oddiy_qidirish():
    """Berilgan tugun uchun tanlangan predikatni (merosiy bo‘lsa ham) topish"""
    tugun = combo_tugun.get().strip()
    predikat = combo_predikat.get().strip()

    if not tugun or not predikat:
        messagebox.showwarning("Diqqat", "Ikkala maydonni ham tanlang!")
        return

    matn_oyna.delete(1.0, tk.END)

    # Hamma merosiy munosabatlarni olamiz
    barcha_munosabatlar = barcha_munosabatlarni_topish(tugun)

    # Qidirish
    for m in barcha_munosabatlar:
        if m["relation"] == predikat:
            satr = f"{m['tugun']} {m['relation']} {m['target']}"
            matn_oyna.insert(tk.END, satr + "\n")
            return


def batafsil_qidirish():
    """Berilgan tugunning barcha (merosiy) munosabatlarini chiqarish"""
    tugun = combo_tugun.get().strip()

    if not tugun:
        messagebox.showwarning("Diqqat", "Tugunni tanlang!")
        return

    natijalar = barcha_munosabatlarni_topish(tugun)

    matn_oyna.delete(1.0, tk.END)

    if natijalar:
        for m in natijalar:
            satr = f"{m['tugun']} {m['relation']} {m['target']}"
            matn_oyna.insert(tk.END, satr + "\n")



# ========================
# GUI TUZILISHI
# ========================

oyna = tk.Tk()
oyna.title("Sematik Tahlilchi (O‘zbekcha)")
oyna.geometry("700x520")
oyna.resizable(True, True)

# INPUTLAR BLOKI
input_blok = ttk.Frame(oyna, padding="10")
input_blok.pack(fill=tk.X)

ttk.Label(input_blok, text="1. Tugunni tanlang:").pack(anchor=tk.W)
combo_tugun = ttk.Combobox(input_blok, values=barcha_tugunlar, state="readonly", width=68)
combo_tugun.pack(fill=tk.X, pady=3)
combo_tugun.bind("<<ComboboxSelected>>", tugun_tanlanganda)

ttk.Label(input_blok, text="2. Predikat turini tanlang:").pack(anchor=tk.W)
combo_predikat = ttk.Combobox(input_blok, values=[], state="readonly", width=68)
combo_predikat.pack(fill=tk.X, pady=3)

# TUGMALAR
tugmalar_bloki = ttk.Frame(input_blok)
tugmalar_bloki.pack(pady=8)

ttk.Button(tugmalar_bloki, text="Qidirish", command=oddiy_qidirish).pack(side=tk.LEFT, padx=5)
ttk.Button(tugmalar_bloki, text="Batafsil chiqarish", command=batafsil_qidirish).pack(side=tk.LEFT, padx=5)

# NATIJALAR BLOKI
ttk.Label(oyna, text="Natijalar:").pack(anchor=tk.W, padx=10)
matn_oyna = scrolledtext.ScrolledText(oyna, wrap=tk.WORD, width=80, height=20)
matn_oyna.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

# ENTER bosilganda ham qidirish
oyna.bind("<Return>", lambda event: oddiy_qidirish())

# Dastur ishga tushishi
oyna.mainloop()
