import json
import re
import tkinter as tk
from tkinter import ttk, messagebox, font

KEYWORDS_FILE = "ner_database.json"

try:
    with open(KEYWORDS_FILE, "r", encoding="utf-8") as f:
        keywords = json.load(f)
except FileNotFoundError:
    messagebox.showerror("Xato", f"'{KEYWORDS_FILE}' fayli topilmadi!\nFayl shu papkada bo'lishi kerak.")
    exit()

# ─── NER funksiyalari ───────────────────────────────────────────────

def find_entities_from_list(text, words, entity_type):
    results = []
    words = sorted(words, key=len, reverse=True)

    suffix = r"(?:ning|ni|ga|da|dan|gacha|dagi|dagi|ga|lar|lari|imiz|ingiz|si|i|n)?"

    for word in words:
        pattern = r"(?<!\w)" + re.escape(word) + suffix + r"(?!\w)"

        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            results.append({
                "entity": match.group(),
                "base": word,
                "type": entity_type,
                "start": match.start(),
                "end": match.end()
            })

    return results


def find_dates(text):
    results = []

    months = r"yanvar|fevral|mart|aprel|may|iyun|iyul|avgust|sentabr|sentyabr|oktabr|noyabr|dekabr"

    patterns = [
        r"\b\d{4}[- ]?yil(?:da|ning|gacha|dan)?\b",
        r"\b\d{1,2}\.\d{1,2}\.\d{4}\b",
        r"\b\d{1,2}/\d{1,2}/\d{4}\b",
        rf"\b\d{{1,2}}[- ]?(?:{months})[- ]?\d{{4}}[- ]?yil(?:da)?\b",
        rf"\b\d{{1,2}}\s+(?:{months})\s+\d{{4}}(?:-yil)?(?:da)?\b",
        rf"\b(?:{months})\s+\d{{4}}[- ]?yil(?:da)?\b"
    ]

    for pattern in patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            results.append({
                "entity": match.group(),
                "type": "DATE",
                "start": match.start(),
                "end": match.end()
            })

    return results


def find_money(text):
    results = []

    currency = r"soʻm|so'm|sum|dollar|usd|yevro|euro|rubl"
    amount_word = r"ming|million|mln|milliard|mlrd|trillion"

    patterns = [
        rf"\b\d+(?:[.,]\d+)?\s*(?:{currency})\b",
        rf"\b\d+(?:[.,]\d+)?\s*(?:{amount_word})\s*(?:{currency})?\b",
        rf"\b\d+(?:[.,]\d+)?\s*(?:{amount_word})?\s*(?:AQSH\s+dollari|AQSh\s+dollari)\b"
    ]

    for pattern in patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            results.append({
                "entity": match.group(),
                "type": "MONEY",
                "start": match.start(),
                "end": match.end()
            })

    return results


def find_numbers(text):
    results = []

    units = r"kg|km|sm|mm|metr|m|litr|gb|mb|tb|foiz"
    patterns = [
        rf"\b\d+(?:[.,]\d+)?\s*(?:{units})\b",
        r"\b\d+(?:[.,]\d+)?%",
        r"\b-?\d+(?:[.,]\d+)?\s?°C\b"
    ]

    for pattern in patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            results.append({
                "entity": match.group(),
                "type": "NUMBER",
                "start": match.start(),
                "end": match.end()
            })

    return results


def find_times(text):
    results = []

    patterns = [
        r"\bsoat\s+\d{1,2}:\d{2}(?::\d{2})?\b",
        r"\b\d{1,2}:\d{2}(?::\d{2})?\b",
        r"\bsoat\s+\d{1,2}\b"
    ]

    for pattern in patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            results.append({
                "entity": match.group(),
                "type": "TIME",
                "start": match.start(),
                "end": match.end()
            })

    return results


def remove_overlaps(entities):
    priority = {
        "ORGANIZATION": 1,
        "PERSON": 2,
        "LOCATION": 3,
        "DATE": 4,
        "TIME": 5,
        "MONEY": 6,
        "NUMBER": 7
    }

    entities = sorted(
        entities,
        key=lambda x: (
            x["start"],
            -(x["end"] - x["start"]),
            priority.get(x["type"], 99)
        )
    )

    result = []

    for ent in entities:
        overlap = False

        for saved in result:
            if ent["start"] < saved["end"] and ent["end"] > saved["start"]:
                overlap = True
                break

        if not overlap:
            result.append(ent)

    return result

def ner(text):
    entities = []
    entities.extend(find_entities_from_list(text, keywords.get("ORGANIZATION", []), "ORGANIZATION"))
    entities.extend(find_entities_from_list(text, keywords.get("PERSON", []), "PERSON"))
    entities.extend(find_entities_from_list(text, keywords.get("LOCATION", []), "LOCATION"))
    entities.extend(find_entities_from_list(text, keywords.get("TIME", []), "TIME"))
    entities.extend(find_entities_from_list(text, keywords.get("NUMBER", []), "NUMBER"))
    entities.extend(find_dates(text))
    entities.extend(find_money(text))
    entities.extend(find_numbers(text))
    entities.extend(find_times(text))
    entities = remove_overlaps(entities)
    entities.sort(key=lambda x: x["start"])
    return entities

# ─── Ranglar ────────────────────────────────────────────────────────

COLORS = {
    "PERSON":       {"bg": "#e8d5ff", "fg": "#5b21b6", "label": "Shaxs"},
    "LOCATION":     {"bg": "#d1fae5", "fg": "#065f46", "label": "Joy"},
    "ORGANIZATION": {"bg": "#fef3c7", "fg": "#92400e", "label": "Tashkilot"},
    "TIME":         {"bg": "#dbeafe", "fg": "#1e40af", "label": "Vaqt"},
    "NUMBER":       {"bg": "#fce7f3", "fg": "#9d174d", "label": "Son"},
    "DATE":         {"bg": "#e0f2fe", "fg": "#0c4a6e", "label": "Sana"},
    "MONEY":        {"bg": "#dcfce7", "fg": "#14532d", "label": "Pul"},
}

# ─── GUI ─────────────────────────────────────────────────────────────

class NerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("O'zbek NER — Obyektlarni Aniqlash")
        self.geometry("900x680")
        self.minsize(700, 500)
        self.configure(bg="#f8fafc")
        self._build_ui()

    def _build_ui(self):
        # ── Header
        hdr = tk.Frame(self, bg="#1e293b", pady=14)
        hdr.pack(fill="x")
        tk.Label(hdr, text="O'zbek NER", font=("Arial", 18, "bold"),
                 bg="#1e293b", fg="#6ee7b7").pack(side="left", padx=20)
        tk.Label(hdr, text="Nomlangan Obyektlarni Aniqlash Tizimi",
                 font=("Arial", 10), bg="#1e293b", fg="#94a3b8").pack(side="left")

        # ── Legend
        leg_frame = tk.Frame(self, bg="#f1f5f9", pady=8)
        leg_frame.pack(fill="x", padx=0)
        tk.Label(leg_frame, text="Kategoriyalar:", font=("Arial", 9, "bold"),
                 bg="#f1f5f9", fg="#64748b").pack(side="left", padx=(16, 8))
        for typ, info in COLORS.items():
            pill = tk.Label(leg_frame, text=f"  {info['label']}  ",
                            font=("Arial", 9, "bold"),
                            bg=info["bg"], fg=info["fg"],
                            relief="flat", padx=2, pady=2)
            pill.pack(side="left", padx=3)

        # ── Main area
        main = tk.Frame(self, bg="#f8fafc")
        main.pack(fill="both", expand=True, padx=16, pady=12)

        # Sol: kiritish
        left = tk.Frame(main, bg="#f8fafc")
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))

        tk.Label(left, text="Matn kiriting:", font=("Arial", 10, "bold"),
                 bg="#f8fafc", fg="#334155").pack(anchor="w")

        inp_frame = tk.Frame(left, bg="#e2e8f0", bd=1, relief="flat")
        inp_frame.pack(fill="both", expand=True, pady=(4, 0))

        self.input_text = tk.Text(inp_frame, font=("Arial", 12), wrap="word",
                                  relief="flat", bd=8, fg="#1e293b",
                                  insertbackground="#6ee7b7",
                                  selectbackground="#bfdbfe")
        self.input_text.pack(fill="both", expand=True)
        self.input_text.bind("<Control-Return>", lambda e: self.analyze())

        hint = tk.Label(left, text="Ctrl+Enter — tahlil qilish",
                        font=("Arial", 8), bg="#f8fafc", fg="#94a3b8")
        hint.pack(anchor="e")

        # Tugmalar
        btn_frame = tk.Frame(left, bg="#f8fafc")
        btn_frame.pack(fill="x", pady=8)

        self.btn_analyze = tk.Button(btn_frame, text="▶  Tahlil qilish",
                                     font=("Arial", 11, "bold"),
                                     bg="#6ee7b7", fg="#064e3b",
                                     activebackground="#34d399",
                                     relief="flat", padx=18, pady=8,
                                     cursor="hand2", command=self.analyze)
        self.btn_analyze.pack(side="left", padx=(0, 8))

        tk.Button(btn_frame, text="✕  Tozalash",
                  font=("Arial", 10), bg="#f1f5f9", fg="#64748b",
                  activebackground="#e2e8f0", relief="flat",
                  padx=14, pady=8, cursor="hand2",
                  command=self.clear_all).pack(side="left")

        self.status_var = tk.StringVar(value="Matn kiriting va tahlil qilish tugmasini bosing")
        tk.Label(left, textvariable=self.status_var, font=("Arial", 9),
                 bg="#f8fafc", fg="#64748b").pack(anchor="w")

        # O'ng: natijalar
        right = tk.Frame(main, bg="#f8fafc", width=340)
        right.pack(side="right", fill="both", padx=(8, 0))
        right.pack_propagate(False)

        # Belgilangan matn
        tk.Label(right, text="Belgilangan matn:", font=("Arial", 10, "bold"),
                 bg="#f8fafc", fg="#334155").pack(anchor="w")

        hl_frame = tk.Frame(right, bg="#e2e8f0", bd=1, relief="flat")
        hl_frame.pack(fill="x", pady=(4, 10))

        self.highlight_text = tk.Text(hl_frame, font=("Arial", 11), wrap="word",
                                      relief="flat", bd=8, height=7,
                                      fg="#1e293b", state="disabled",
                                      cursor="arrow")
        self.highlight_text.pack(fill="both")

        for typ, info in COLORS.items():
            self.highlight_text.tag_configure(typ, background=info["bg"],
                                              foreground=info["fg"],
                                              font=("Arial", 11, "bold"))

        # Jadval
        tk.Label(right, text="Topilgan obyektlar:", font=("Arial", 10, "bold"),
                 bg="#f8fafc", fg="#334155").pack(anchor="w")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("NER.Treeview", font=("Arial", 10), rowheight=28,
                        background="#ffffff", fieldbackground="#ffffff",
                        borderwidth=0)
        style.configure("NER.Treeview.Heading", font=("Arial", 9, "bold"),
                        background="#e2e8f0", foreground="#475569", relief="flat")
        style.map("NER.Treeview", background=[("selected", "#bfdbfe")])

        tree_frame = tk.Frame(right, bg="#e2e8f0", bd=1, relief="flat")
        tree_frame.pack(fill="both", expand=True, pady=(4, 0))

        self.tree = ttk.Treeview(tree_frame, columns=("entity", "type", "pos"),
                                  show="headings", style="NER.Treeview")
        self.tree.heading("entity", text="Obyekt")
        self.tree.heading("type",   text="Tur")
        self.tree.heading("pos",    text="Pozitsiya")
        self.tree.column("entity", width=130, anchor="w")
        self.tree.column("type",   width=100, anchor="center")
        self.tree.column("pos",    width=80,  anchor="center")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

        # Stat bar
        self.stat_frame = tk.Frame(self, bg="#f1f5f9", pady=6)
        self.stat_frame.pack(fill="x", side="bottom")
        self.stat_labels = {}
        for typ, info in COLORS.items():
            lbl = tk.Label(self.stat_frame, text="", font=("Arial", 9, "bold"),
                           bg=info["bg"], fg=info["fg"], padx=8, pady=2)
            lbl.pack(side="left", padx=4)
            lbl.pack_forget()
            self.stat_labels[typ] = lbl

        self.total_label = tk.Label(self.stat_frame, text="",
                                    font=("Arial", 9), bg="#f1f5f9", fg="#64748b")
        self.total_label.pack(side="right", padx=12)

    def analyze(self):
        text = self.input_text.get("1.0", "end-1c").strip()
        if not text:
            self.status_var.set("⚠  Matn bo'sh!")
            return

        self.btn_analyze.config(state="disabled", text="⏳  Tahlil...")
        self.update()

        entities = ner(text)

        # Highlighted text
        self.highlight_text.config(state="normal")
        self.highlight_text.delete("1.0", "end")
        self.highlight_text.insert("1.0", text)
        for ent in entities:
            start = f"1.0 + {ent['start']} chars"
            end   = f"1.0 + {ent['end']} chars"
            self.highlight_text.tag_add(ent["type"], start, end)
        self.highlight_text.config(state="disabled")

        # Jadval
        for row in self.tree.get_children():
            self.tree.delete(row)

        counts = {}
        for ent in entities:
            t = ent["type"]
            counts[t] = counts.get(t, 0) + 1
            label = COLORS.get(t, {}).get("label", t)
            self.tree.insert("", "end", values=(
                ent["entity"], label, f"[{ent['start']}:{ent['end']}]"
            ))

        # Stat bar
        for typ, lbl in self.stat_labels.items():
            if typ in counts:
                lbl.config(text=f"{COLORS[typ]['label']}: {counts[typ]}")
                lbl.pack(side="left", padx=4)
            else:
                lbl.pack_forget()

        total = len(entities)
        self.total_label.config(text=f"Jami: {total} ta obyekt")

        self.status_var.set(f"✓  {total} ta obyekt topildi")
        self.btn_analyze.config(state="normal", text="▶  Tahlil qilish")

    def clear_all(self):
        self.input_text.delete("1.0", "end")
        self.highlight_text.config(state="normal")
        self.highlight_text.delete("1.0", "end")
        self.highlight_text.config(state="disabled")
        for row in self.tree.get_children():
            self.tree.delete(row)
        for lbl in self.stat_labels.values():
            lbl.pack_forget()
        self.total_label.config(text="")
        self.status_var.set("Matn kiriting va tahlil qilish tugmasini bosing")


if __name__ == "__main__":
    app = NerApp()
    app.mainloop()