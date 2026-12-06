import json
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

# --- JSON fayldan ma’lumotlarni olish ---
def yukla_qoidalar(path: Path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        messagebox.showerror("Xato", f"Ma'lumot yuklanmadi: {e}")
        return {"branches": [], "fallback": "Tezkor tayyorlov markazi"}


# --- Ma’lumot manzili ---
DATA_PATH = Path("Harbiy_SQ.json")
qoidalar = yukla_qoidalar(DATA_PATH)

# --- Asosiy oyna ---
root = tk.Tk()
root.title("Harbiy sohaga qabul - Ekspert tizim")
root.geometry("500x750")
root.resizable(True, True)

style = ttk.Style()
style.theme_use("default")
style.configure("TLabel", font=("Arial", 12))
style.configure("TButton", font=("Arial", 11))
style.configure("TCheckbutton", font=("Arial", 11))

# --- O'zgaruvchilar ---
tanlangan_asosiy = {}
asosiy_tanlovlar = []
tanlangan_bosh_qoshin = None
tanlangan_qoshimcha = tk.StringVar(value="")
aniqlangan_qoshin = None  # ✅ 2-masala uchun (qoshin aniqlangach, qayta bosishga yo‘l yo‘q)

def boshlash():
    """Barcha elementlarni o'chirish va dastlabki sahifani yaratish"""
    global aniqlangan_qoshin
    aniqlangan_qoshin = None  # ✅ har safar qayta tanlashda yangilansin
    for widget in root.winfo_children():
        widget.destroy()

    ttk.Label(root, text="1-qism: 3 ta asosiy ko‘nikma tanlang:",
              font=("Arial", 13, "bold")).pack(pady=10)

    asosiy_frame = ttk.Frame(root)
    asosiy_frame.pack(pady=5)

    global tanlangan_asosiy, asosiy_tanlovlar
    tanlangan_asosiy = {}
    asosiy_tanlovlar = []

    # Tartibli ko‘nikmalarni yig‘ish
    asosiy_kon = []
    for branch in qoidalar.get("branches", []):
        for skill in branch.get("conditions", []):
            if skill not in asosiy_kon:
                asosiy_kon.append(skill)

    for skill in asosiy_kon:
        var = tk.BooleanVar()
        tanlangan_asosiy[skill] = var
        asosiy_tanlovlar.append(var)
        cb = ttk.Checkbutton(asosiy_frame, text=skill, variable=var)
        cb.pack(anchor="w", padx=20, pady=2)

    ttk.Button(root, text="Qo‘shin turini aniqlash", command=lambda: aniqlash(asosiy_frame)).pack(pady=10)

    ttk.Separator(root, orient="horizontal").pack(fill="x", pady=10)

    ttk.Label(root, text="2-qism: Qo‘shimcha ko‘nikmani tanlang:",
              font=("Arial", 13, "bold")).pack(pady=10)

    global qoshimcha_frame
    qoshimcha_frame = ttk.Labelframe(root, text="Qo‘shimcha ko‘nikmalar", padding=10)
    qoshimcha_frame.pack(pady=5)
    qoshimcha_frame.state(["disabled"])

    # Qo‘shimcha ko‘nikmalarni chiqarish
    qoshimcha_kon = []
    for branch in qoidalar.get("branches", []):
        for sub in branch.get("sub_units", []):
            if sub["extra"] not in qoshimcha_kon:
                qoshimcha_kon.append(sub["extra"])

    for extra in qoshimcha_kon:
        rb = ttk.Radiobutton(qoshimcha_frame, text=extra,
                             variable=tanlangan_qoshimcha, value=extra)
        rb.pack(anchor="w", padx=20, pady=2)

    ttk.Button(root, text="Natijani bilish", command=hisobla_natija).pack(pady=15)


def aniqlash(frame):
    """Qo‘shin turini aniqlash"""
    global tanlangan_bosh_qoshin, aniqlangan_qoshin

    # tanlangan = {s for s, v in tanlangan_asosiy.items() if v.get()}
    tanlangan = set()
    for s, v in tanlangan_asosiy.items():
        if v.get():
            tanlangan.add(s)

    if len(tanlangan) != 3:
        messagebox.showwarning("Xatolik", "Aniqlash uchun 3 ta ko‘nikma tanlang!")
        aniqlangan_qoshin = ""
        return

    branchlar = qoidalar.get("branches", [])

    # Har bir qo‘shindan bittadan bo‘lsa — Harbiy aviatashuvchi
    har_biridan_bitta = all(any(skill in tanlangan for skill in b["conditions"]) for b in branchlar)
    if har_biridan_bitta:
        aniqlangan_qoshin = {"name": qoidalar["special_combination"]["result"]}
        qoshimcha_frame.state(["!disabled"])
        messagebox.showinfo("Natija", "Siz Harbiy aviatashuvchi qo‘shiniga yo‘naltirildingiz.")
        return

    # 3 ta bir qo‘shinda bo‘lsa — to‘g‘ridan to‘g‘ri shu
    for b in branchlar:
        if set(b["conditions"]) == tanlangan:
            aniqlangan_qoshin = b
            qoshimcha_frame.state(["!disabled"])
            messagebox.showinfo("Natija", f"Siz {b['name']} qo‘shiniga yo‘naltirildingiz.")
            return

    # Agar 2 tasi mos bo‘lsa — yetishmayotgan ko‘nikmani so‘rash
    for b in branchlar:
        mos = tanlangan & set(b["conditions"])
        if len(mos) == 2:
            yetishmayotgan = (set(b["conditions"]) - tanlangan).pop()
            javob = messagebox.askyesno("Savol", f"Sizda '{yetishmayotgan}' ko‘nikmasi ham bormi?")
            if javob:
                aniqlangan_qoshin = b
                qoshimcha_frame.state(["!disabled"])
                messagebox.showinfo("Natija", f"Siz {b['name']} qo‘shiniga yo‘naltirildingiz.")
                return
            else:
                messagebox.showinfo("Ma'lumot", "Bu qo‘shinga mos emassiz.")
                return

    messagebox.showinfo("Natija", qoidalar.get("fallback"))


def hisobla_natija():
    """Natijani ko‘rsatish"""
    global aniqlangan_qoshin

    if not aniqlangan_qoshin:
        messagebox.showwarning("Eslatma", "Avval qo‘shin turini aniqlang!")
        return

    tanlangan_extra = tanlangan_qoshimcha.get()
    if not tanlangan_extra:
        messagebox.showwarning("Xatolik", "Qo‘shimcha yo‘nalishni tanlang!")
        return

    branch = aniqlangan_qoshin
    if "sub_units" not in branch:
        messagebox.showinfo("Natija", f"Siz {branch['name']} qo‘shiniga qabul qilindingiz.")
        return

    mos_extralar = {sub["extra"] for sub in branch["sub_units"]}
    if tanlangan_extra not in mos_extralar:
        messagebox.showwarning("Mos emas", "Bu ko‘nikma tanlangan qo‘shin turiga mos emas.")
        return

    yo_nalish = next((sub["name"] for sub in branch["sub_units" ] if sub["extra"] == tanlangan_extra), None)

    if yo_nalish:
        messagebox.showinfo("Natija", f"Siz {branch['name']} qo‘shiniga, '{yo_nalish}' yo`nalishiga qabul qilindingiz.")
    else:
        messagebox.showinfo("Natija", f"Siz {branch['name']} qo‘shiniga qabul qilindingiz.")


boshlash()
root.mainloop()
