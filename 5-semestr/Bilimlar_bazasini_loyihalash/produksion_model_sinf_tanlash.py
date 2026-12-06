import tkinter as tk
from tkinter import ttk, messagebox

# --- Atributlar va qiymatlar ---
atributlar = {
    1: "Yosh",
    2: "Jinsi",
    3: "O‘qish qobiliyati",
    4: "Ijtimoiy ko‘nikmalar",
    5: "Jismoniy salomatlik",
    6: "Qo‘shimcha ehtiyojlar",
    7: "Ota-ona roziligi",
    8: "Oldingi ta’lim darajasi",
    9: "Til bilishi",
    10: "Maktab turi (sinfi)"
}

qiymatlar = {
    1: "Yosh (6-10)",
    2: "O‘rta yosh (11-15)",
    3: "Keksalik (16-18)",
    4: "Erkak",
    5: "Ayol",
    6: "Yuqori (yaxshi)",
    7: "O‘rta (normal)",
    8: "Past (zaif)",
    9: "Bor",
    10: "Yo‘q",
    11: "Oddiy sinf",
    12: "Maxsus sinf",
    13: "Sport yo‘nalishi",
    14: "Til yo‘nalishi"
}

# --- Qoidalar: [(atribut, qiymat), ...] → natija_kod
qoidalar = [
    ([(1, 1), (3, 6), (4, 6)], 11),  # P1
    ([(1, 2), (3, 7), (6, 9)], 12),  # P2
    ([(5, 6), (3, 6), (7, 9)], 13),  # P3
    ([(9, 9), (3, 6), (4, 6)], 14),  # P4
    ([(1, 1), (5, 6), (7, 9)], 11),  # P5
    ([(6, 9), (7, 9)], 12),          # P6
    ([(5, 6), (3, 6)], 13),          # P7
    ([(1, 3), (4, 7), (9, 10)], 11), # P8
    ([(1, 2), (3, 8), (6, 10)], 12), # P9
    ([(5, 7), (4, 6), (7, 9)], 13),  # P10
]

# --- Asosiy oyna ---
root = tk.Tk()
root.title("Maktab turi aniqlash — Produksiya tizimi")
root.geometry("600x800")
root.resizable(True, True)

style = ttk.Style()
style.theme_use("default")
style.configure("TLabel", font=("Arial", 11))
style.configure("TButton", font=("Arial", 11, "bold"))
style.configure("TRadiobutton", font=("Arial", 10))

# --- Foydalanuvchi tanlovlari ---
tanlovlar = {}

# --- Sahifani qurish ---
def sahifani_qur():
    for widget in root.winfo_children():
        widget.destroy()

    ttk.Label(root, text="O‘quvchining ma’lumotlarini tanlang:",
              font=("Arial", 14, "bold")).pack(pady=10)

    canvas = tk.Canvas(root)
    scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    scrollable_frame = ttk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    # Har bir atribut uchun radiobutton guruhini yaratish
    for attr_id in range(1, 10):  # 10-attribut (natija) tanlanmaydi
        attr_nomi = atributlar[attr_id]
        frame = ttk.LabelFrame(scrollable_frame, text=attr_nomi, padding=10)
        frame.pack(fill="x", padx=10, pady=5)

        # Qiymatlarni filtrlash
        if attr_id == 1:  # Yosh
            qiymat_ids = [1, 2, 3]
        elif attr_id == 2:  # Jinsi
            qiymat_ids = [4, 5]
        elif attr_id in [3, 4, 5]:  # O‘qish, ijtimoiy, jismoniy
            qiymat_ids = [6, 7, 8]
        elif attr_id in [6, 7, 9]:  # Qo‘shimcha ehtiyojlar, ota-ona roziligi, til bilishi
            qiymat_ids = [9, 10]
        elif attr_id == 8:  # Oldingi ta'lim — hozircha ishlatilmaydi, lekin qo'shamiz
            qiymat_ids = [6, 7, 8]
        else:
            qiymat_ids = []

        var = tk.IntVar(value=0)
        tanlovlar[attr_id] = var

        for q_id in qiymat_ids:
            rb = ttk.Radiobutton(frame, text=qiymatlar[q_id], variable=var, value=q_id)
            rb.pack(anchor="w", padx=10, pady=2)

    canvas.pack(side="left", fill="both", expand=True, padx=10)
    scrollbar.pack(side="right", fill="y")

    ttk.Button(root, text="Maktab turini aniqlash", command=aniqla).pack(pady=15)


def aniqla():
    # Foydalanuvchi tanlovlarni yig'ish
    faktlar = {}
    for attr_id, var in tanlovlar.items():
        qiymat = var.get()
        if qiymat != 0:
            faktlar[attr_id] = qiymat

    # Hech bo'lmaganda 2 ta atribut tanlangan bo'lishi kerak (qoidalar kamida 2-3 shartli)
    if len(faktlar) < 2:
        messagebox.showwarning("Eslatma", "Kamida 2 ta atribut tanlang!")
        return

    # Qoidalar bo'yicha tekshirish
    for shartlar, natija_kodi in qoidalar:
        if all(faktlar.get(attr) == qiymat for attr, qiymat in shartlar):
            natija = qiymatlar[natija_kodi]
            messagebox.showinfo("Natija", f"O‘quvchi quyidagi sinfga tavsiya etiladi:\n\n✅ {natija}")
            return

    messagebox.showinfo("Natija", "Hech qaysi qoida mos kelmadi.\nTavsiya etilgan sinf: Oddiy sinf")


# Dasturni ishga tushirish
sahifani_qur()
root.mainloop()