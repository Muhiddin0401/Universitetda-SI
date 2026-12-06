# 7-semestr

## Neyron tarmoqlar
Papka: [Neyron_tarmoqlar](Neyron_tarmoqlar). Barchasi numpy bilan, freymvorksiz.

| Fayl | Nima qiladi |
|---|---|
| `1_svertka_ikki_filtr.py` | 4x4 matritsaga ketma-ket ikki xil 2x2 filtr (yadro) bilan svertka amali, qo'lda hisoblash |
| `2_svertka_nol_bilan_toldirish.py` | Chetlari nol bilan to'ldirilgan (padding) matritsa ustida ko'p qadamli svertka |
| `perseptron.py` | Perseptronni `data.txt`dagi ikki sinfli ma'lumotda o'qitish (70% train, 30% test) va aniqligini baholash |
| `backpropagation_narx_bashorati.py` | Bir yashirin qatlamli (8 neyron) tarmoq, **backpropagation** bilan o'qitiladi. Kvartira narxini maydon, xonalar soni, qavat va boshqa belgilar bo'yicha bashorat qiladi (`back_data.csv`) |

## Berilganlarni intellektual tahlili
Papka: [Berilganlarni_intellektual_tahlili](Berilganlarni_intellektual_tahlili). Fayl nomidagi raqam darslikdagi masala raqami, masalan `2_10` — 2.10-masala.

| Fayl | Nima qiladi |
|---|---|
| `1_9_karrali_korrelyatsiya.py` | Bir alomatning boshqa alomatlar to'plami bilan karrali korrelyatsiya koeffitsiyenti (korrelyatsiya matritsasi determinantlari orqali) |
| `2_10_alomat_intervallarini_ajratish.py` | Har bir son alomatni ikki sinfni eng yaxshi ajratadigan intervallarga rekursiv bo'lish (talabalar va Iris ma'lumotlari) |
| `2_27_alomatlar_vazni.py` | Ikki qiymatli alomatlarning sinflarni ajratishdagi vaznini (λ, β, μ) hisoblash |
| `2_27_bir_xillik_tekshiruvi.py` | 2.27-masala uchun yordamchi tekshiruv |
| `3_1_k_means_klasterlash.py` | Mijozlar ma'lumotini (yosh, daromad, xaridlar) K-means bilan klasterlash va grafikda ko'rsatish |
| `3_1_k_medoids_klasterlash.py` | Xuddi shu ma'lumotni K-medoids bilan klasterlash, boshlang'ich medoidlar zichlik bo'yicha tanlanadi |
| `3_1_dbscan_klasterlash.py` | DBSCAN, Evklid va Chebishev masofalari bilan, normallashtirilgan ma'lumotda |
| `4_9_alomatlar_juftligini_baholash.py` | Son va nominal alomatlar juftliklarining sinflarni ajratish qobiliyatini baholash va eng yaxshi juftlikni tanlash |

## Tabiiy tilga ishlov berish
Papka: [Tabiiy_tilga_ishlov_berish](Tabiiy_tilga_ishlov_berish)

| Fayl | Nima qiladi |
|---|---|
| `2_7_20_tfidf_oxshashlik.py` | `2_7_20_jumlalar.txt`dagi jumlalar uchun TF-IDF matritsasi va jumlalar o'xshashligi matritsasi. Natija `tfidf_matritsa.csv` va `oxshashlik_matritsa.csv`ga yoziladi |
| `2_7_21_tfidf_kalit_sozlar.py` | Har bir matnning TF-IDF bo'yicha eng muhim 5 ta kalit so'zi. O'zbekcha qo'shimchalarni (-lar, -ning, -da…) kesib tashlovchi oddiy stemming va o'xshash so'zlarni birlashtirish bor. Natija `tfidf_natija.csv`da |
| `matn_vektorizatsiya_sbert.py` | `data/` papkasidagi 20 ta matnni `paraphrase-multilingual-MiniLM-L12-v2` (sentence-transformers) bilan vektorlarga aylantiradi. Natija `text_vectors.csv`da |
| `zichlik_tahlili.py` | Matn vektorlari orasidagi kosinus masofasi va har bir matnning K ta eng yaqin qo'shniga asoslangan zichligi (K = 2…5) |

`data/` va `matnlar/` papkalarida mavzular bo'yicha guruhlangan (ta'lim, siyosat, huquq…) 20 ta o'zbekcha matn bor. Ularning tavsifi `data.json`da.

## Kriptografiya
Papka: [Kriptografiya](Kriptografiya). SI fani emas.

| Fayl | Nima qiladi |
|---|---|
| `rsa_oddiy_shifrlash.py` | Kichik tub sonlar (p = 17, q = 19) bilan RSA'ning o'quv namunasi: kalit yaratish, shifrlash va ochish |
| `rsa_oaep_aes_gibrid.py` | 2048 bitli RSA-OAEP va AES-GCM bilan gibrid shifrlash: RSA bilan qancha uzun xabarni shifrlash mumkinligi va katta matn uchun gibrid sxema (`cryptography` kutubxonasi) |
| `diffie_hellman_aes_gcm.py` | Diffie–Hellman kalit almashuvi, umumiy kalitdan HKDF orqali AES kalitini olish va xabarni AES-GCM bilan shifrlash |

Eslatma: `diffie_hellman_aes_gcm.py` faylining boshi saqlanmagan. Unda `import` qatorlari hamda `P` va `g` parametrlari yo'q, shuning uchun fayl hozircha shu holida ishlamaydi.

## Mobil ilovalar yaratish
Papka: [Mobil_ilovalar_yaratish](Mobil_ilovalar_yaratish). SI fani emas. **Dart** va **Flutter**.

- `1_topshiriq.dart`, `2_*_topshiriq.dart` — satrlar va konsol bilan ishlash bo'yicha Dart topshiriqlari.
- `topshiriqlar/bin/` — laboratoriya ishlari (1–11-lab), Dart konsol dasturlari. Nom formati: `<lab>lab_<masala>_topshiriq.dart`.
- `Ilova/` — **jismoniy faollik monitoringi** mobil ilovasi (Flutter). Qadam sanash (pedometr va akselerometr), mashqlar, GPS orqali masofa, kunlik, haftalik va oylik statistika grafiklari, maqsadlar, eslatmalar, sqflite'da offline saqlash, o'zbek va rus tillari. Batafsil: [Ilova/README.md](Mobil_ilovalar_yaratish/Ilova/README.md). Loyiha hujjati `Ilova/hujjatlar/` papkasida.

```bash
cd Mobil_ilovalar_yaratish/Ilova
flutter pub get
flutter run
```

`build/` va `.dart_tool/` papkalari repoga kiritilmagan, `flutter pub get` va `flutter run` ularni qayta yaratadi.
