import json
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

# --- JSON'dan ma'lumot yuklash ---
def yuklash_yol(path: Path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        messagebox.showerror("Xato", f"Ma'lumot yuklanishda xato: {e}")
        return {"branches": [], "fallback": "Tezkor tayyorlov markazi"}

MALUMOT_YOLI = Path("Harbiy_SQ.json")
qoidalar = yuklash_yol(MALUMOT_YOLI)

# --- Asosiy oyna ---
oyna = tk.Tk()
oyna.title("Harbiy sohaga qabul - Ekspert tizim")
oyna.geometry("550x690")

style = ttk.Style()
style.theme_use("default")
style.configure("TLabel", font=("Arial", 12))
style.configure("TButton", font=("Arial", 11))
style.configure("TCheckbutton", font=("Arial", 11))

konikmalar = {}
tanlangan_qoshin = None
konikma_varlar = []
extra_var = tk.StringVar(value="")
extra_buttons = []


def asosiy_va_qoshimcha_oyna():
    ttk.Label(
        oyna,
        text="Harbiy sohaga qabul tizimi",
        font=("Arial", 14, "bold")
    ).pack(pady=10)

    # --- 1-qism: Asosiy ko‘nikmalar ---
    asosiy_frame = ttk.LabelFrame(oyna, text="1-qism: Asosiy qo‘shin uchun (3 ta tanlang)")
    asosiy_frame.pack(fill="x", padx=15, pady=8)

    global konikmalar, konikma_varlar
    konikmalar = {}
    konikma_varlar = []

    asosiy_konikmalar = set()
    for qoshin in qoidalar.get("branches", []):
        asosiy_konikmalar.update(qoshin.get("conditions", []))

    def tekshir_va_cheklov(var):
        tanlangan_soni = sum(v.get() for v in konikma_varlar)
        if tanlangan_soni > 3:
            var.set(False)
            messagebox.showwarning("Cheklov", "Faqat 3 ta ko‘nikma tanlashingiz mumkin!")
        faollashtir_qoshimcha()

    for konikma in sorted(asosiy_konikmalar):
        var = tk.BooleanVar()
        konikmalar[konikma] = var
        konikma_varlar.append(var)
        ttk.Checkbutton(
            asosiy_frame,
            text=konikma,
            variable=var,
            command=lambda v=var: tekshir_va_cheklov(v)
        ).pack(anchor="w", padx=20, pady=2)

    # --- 2-qism: Qo‘shimcha yo‘nalishlar ---
    qoshimcha_frame = ttk.LabelFrame(oyna, text="2-qism: Qo‘shimcha yo‘nalish tanlang")
    qoshimcha_frame.pack(fill="x", padx=15, pady=10)

    global extra_buttons
    extra_buttons = []
    for qoshin in qoidalar.get("branches", []):
        for sub in qoshin.get("sub_units", []):
            rb = ttk.Radiobutton(
                qoshimcha_frame,
                text=f"{sub['extra']} ({qoshin['name']})",
                variable=extra_var,
                value=sub['extra'],
                state="disabled"
            )
            rb.pack(anchor="w", padx=20, pady=2)
            extra_buttons.append((rb, qoshin["name"], sub))

    # --- Pastki tugma ---
    ttk.Button(oyna, text="Natijani bilish", command=yakuniy_natija).pack(pady=15)

    # --- 2-qismni boshqarish ---
    def faollashtir_qoshimcha():
        """3 ta asosiy tanlov bo‘lganda mos qo‘shin yo‘nalishlarini faollashtirish"""
        tanlangan_asosiy = {s for s, v in konikmalar.items() if v.get()}
        if len(tanlangan_asosiy) < 3:
            # hammasini bloklab qo‘yamiz
            for rb, _, _ in extra_buttons:
                rb.config(state="disabled")
            return

        # eng mos qo‘shin aniqlanadi
        eng_mos_qoshin = aniqlash_qoshin(tanlangan_asosiy)
        if not eng_mos_qoshin:
            for rb, _, _ in extra_buttons:
                rb.config(state="disabled")
            return

        # faqat shu qo‘shinga tegishli yo‘nalishlarni yoqamiz
        for rb, qoshin_nomi, _ in extra_buttons:
            if qoshin_nomi == eng_mos_qoshin["name"]:
                rb.config(state="normal")
            else:
                rb.config(state="disabled")

def aniqlash_qoshin(tanlangan_asosiy):
    """Tanlangan asosiy ko‘nikmalar bo‘yicha eng mos qo‘shin aniqlanadi"""
    eng_mos = None
    eng_katta = 0
    for qoshin in qoidalar.get("branches", []):
        shartlar = set(qoshin.get("conditions", []))
        mos_soni = len(tanlangan_asosiy & shartlar)
        if mos_soni > eng_katta:
            eng_katta = mos_soni
            eng_mos = qoshin
    if eng_katta >= 2:
        return eng_mos
    return None


def yakuniy_natija():
    """Foydalanuvchi tanlovlariga asoslanib natijani chiqarish"""
    tanlangan_asosiy = {s for s, v in konikmalar.items() if v.get()}
    tanlangan_extra = extra_var.get()

    if len(tanlangan_asosiy) < 3:
        messagebox.showwarning("Diqqat", "Avvalo 3 ta asosiy ko‘nikmani tanlang!")
        return

    eng_mos_qoshin = aniqlash_qoshin(tanlangan_asosiy)

    if not eng_mos_qoshin:
        messagebox.showinfo("Natija", qoidalar.get("fallback"))
        return

    if not tanlangan_extra:
        messagebox.showinfo("Natija",
                            f"Siz {eng_mos_qoshin['name']} qo‘shiniga qabul qilindingiz.\n"
                            f"Endi qo‘shimcha yo‘nalishni tanlang.")
        return

    # Tanlangan yo‘nalishni aniqlash
    sub_nomi = None
    for sub in eng_mos_qoshin.get("sub_units", []):
        if sub["extra"] == tanlangan_extra:
            sub_nomi = sub["name"]
            break

    messagebox.showinfo(
        "Natija",
        f"Siz {eng_mos_qoshin['name']} qo‘shiniga qabul qilindingiz.\n"
        f"Tanlangan yo‘nalish: {sub_nomi or 'aniqlanmadi'}"
    )


# Dastur ishga tushganda
asosiy_va_qoshimcha_oyna()
oyna.mainloop()
