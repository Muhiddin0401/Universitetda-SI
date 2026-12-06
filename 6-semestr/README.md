# 6-semestr

## Individual loyiha — Q-learning bilan labirintda yo'l topuvchi robot
Papka: [Individual_loyiha](Individual_loyiha)

Tasodifiy labirint DFS bilan yaratiladi. Robot **Q-learning** (mustahkamlab o'qitish) yordamida startdan finishgacha eng qisqa yo'lni o'rganadi. Jarayon pygame'da ko'rsatiladi: tashrif buyurilgan kataklar, robot va topilgan optimal yo'l.

| Fayl | Nima qiladi |
|---|---|
| `q_learning_labirint_robot.py` | Asosiy versiya: Q-jadval, ε-greedy strategiya (`alpha=0.1`, `gamma=0.95`, ε 1.0 dan 0.05 gacha kamayadi), 2500 epizod |
| `labirint_robot_v1.py` | Birinchi versiya: robot o'qitishsiz, stek va orqaga qaytish (backtracking) bilan yo'l qidiradi |
| `labirint_generatsiyasi_animatsiya.py` | Labirint DFS bilan qanday qurilishini qadamma-qadam animatsiyada ko'rsatadi |

```bash
pip install pygame
python q_learning_labirint_robot.py
```

## Mashinali o'qitish
Papka: [Mashinali_oqitish](Mashinali_oqitish). Algoritmlar asosan numpy bilan noldan yozilgan.

| Topshiriq | Fayl | Nima qiladi |
|---|---|---|
| 1. KNN | `01_KNN/knn_optimal_k.py` | KNN klassifikatori. Eng yaxshi `k` har bir obyektni qolganlari bo'yicha bashorat qilish (leave-one-out) orqali tanlanadi (`KNN_data.txt`) |
| | `01_KNN/knn_regressiya.py` | KNN regressiya: matritsadagi qiymatni koordinatalar bo'yicha bashorat qilish, `k` k-fold kross-validatsiya bilan tanlanadi |
| 2. Chiziqli regressiya | `02_chiziqli_regressiya_OLS/eng_kichik_kvadratlar.py` | Eng kichik kvadratlar usuli (OLS) bilan `Y = mX + c` ni qadamma-qadam hisoblash |
| | `02_chiziqli_regressiya_OLS/eng_kichik_kvadratlar_qisqa.py` | Xuddi shu yechimning qisqa versiyasi |
| 3. Qobiq nuqtalar | `03_qobiq_nuqtalar/qobiq_nuqtalar.py` | Ikki sinf chegarasida turgan (bir-biriga eng yaqin) nuqtalarni topish (`nuqtalar.txt`) |
| | `03_qobiq_nuqtalar/qobiq_nuqtalar_qisqa.py` | Qisqa versiyasi |
| 4. Perseptron | `04_perseptron/perseptron.py` | Ikki sinfli perseptron, ma'lumot `data.txt`da |
| 7. DBSCAN | `07_DBSCAN/dbscan_oddiy.py` | Zichlikka asoslangan klasterlash va natijani grafikda chizish |
| Qo'shimcha | `DBSCAN_toliq_versiya/dbscan_numpy.py` | DBSCAN'ning to'liq, hujjatlashtirilgan, sklearn uslubidagi (`fit`, `labels_`) implementatsiyasi |

## Tabiiy tilga ishlov berish
Papka: [Tabiiy_tilga_ishlov_berish](Tabiiy_tilga_ishlov_berish). O'zbek tilidagi matnlar ustida NLP.

| Topshiriq | Fayl | Nima qiladi |
|---|---|---|
| 1. Matn statistikasi | `01_matn_statistikasi/1_*.py` | Biologiyaga oid 107 ta matn (`BioTxt/`) ustida: so'z chastotalari (1.2), bigramlar (1.3), eng katta matn (1.4), kalit so'z qaysi matnda ko'p uchrashi (1.1, 1.5), leksik boylik (1.6), o'rtacha so'z va qator uzunligi (1.8, 1.9), umumiy chastota lug'ati (1.10). Topshiriq sharti `topshiriq_sharti.docx`da |
| 2. Vikipediya korpusi | `02_uzwiki_korpus/Wikipedia/korpus_yaratish.py` | O'zbek Vikipediya dumpidan (`.xml.bz2`) toza matnli korpus (`.jsonl`) yaratadi: wiki-belgilarni tozalaydi, yozuvni (lotin yoki kirill) aniqlaydi, qisqa maqolalarni tashlaydi |
| | `02_uzwiki_korpus/Wikipedia/tokenlar_statistikasi.py` | Korpusdagi tokenlar soni, eng uzun va eng qisqa maqola |
| | `02_uzwiki_korpus/Wikipedia/noyob_sozlar.py` | Lug'at hajmi va eng ko'p uchraydigan 20 ta so'z |
| 3. Matnlarni klasterlash | `03_matnlarni_klasterlash/test_korpus_yaratish.py` | Dumpdan 1000 ta maqolali test korpusini yaratadi |
| | `03_matnlarni_klasterlash/kmeans_klasterlash.py` | TF-IDF + KMeans bilan maqolalarni 5 ta mavzuga ajratish |
| | `03_matnlarni_klasterlash/dbscan_klasterlash.py` | TF-IDF + DBSCAN (kosinus masofasi) |
| 4. So'z vektorlari | `04_word2vec_fasttext/word2vec_fasttext.py` | gensim bilan Word2Vec va FastText modellarini o'qitish, o'xshash so'zlarni topish |
| | `04_word2vec_fasttext/test_korpus_yaratish.py` | 10 000 ta maqolali test korpusini yaratadi |
| 5. Spam filtri | `05_spam_perseptron/spam_perseptron.py` | Kalit so'zlar belgilari asosida xatlarni spam yoki spam emas deb ajratuvchi perseptron |
| 6. NER | `06_NER/nomli_obyektlarni_aniqlash.py` | O'zbekcha matndan shaxs, joy, tashkilot, sana, vaqt, pul va sonlarni topuvchi tkinter dastur. Lug'at `ner_database.json`da, o'zbekcha qo'shimchalar (-ning, -da, -dan…) hisobga olinadi |
| 7. Kitoblar korpusi | `07_kitoblar_korpusi/pdf_dan_korpus.py` | PDF kitoblardan matn ajratib, gaplarga va tokenlarga bo'lish |
| Qo'shimcha | `sozlar_buluti.py` | kun.uz yangiliklari sarlavhalaridan so'zlar buluti (word cloud) |

### Repoga kiritilmagan ma'lumotlar
2-, 3- va 4-topshiriqlar katta Vikipediya fayllari bilan ishlaydi, ular GitHub'ga sig'maydi. Tiklash tartibi:

1. [dumps.wikimedia.org/uzwiki/latest](https://dumps.wikimedia.org/uzwiki/latest/) sahifasidan `uzwiki-latest-pages-articles.xml.bz2` faylini yuklab, `02_uzwiki_korpus/Wikipedia/` papkasiga qo'ying (~290 MB).
2. `korpus_yaratish.py` → `uzwiki_corpus_clean.jsonl` hosil bo'ladi. Bu 2-topshiriq uchun kerak.
3. `03_.../test_korpus_yaratish.py` va `04_.../test_korpus_yaratish.py` → har biri o'z papkasida `uzwiki_corpus_test.json` yaratadi. Bu 3- va 4-topshiriqlar uchun kerak.

7-topshiriq uchun PDF kitoblarni `07_kitoblar_korpusi/Kitoblar/` papkasiga qo'yish kerak. Kitoblar mualliflik huquqi sababli repoga kiritilmagan.

## Amaliyot
Papka: [Amaliyot](Amaliyot). Real ko'rinishdagi kichik ma'lumotlar to'plamlarida (`NN_data.csv`, ajratuvchi `|`) ML modellarini **kutubxonasiz** yozish.

| Fayl | Nima qiladi |
|---|---|
| `01_kredit_riskini_aniqlash.py` | Yosh, daromad, kredit summasi va kredit tarixi bo'yicha kredit berish-bermaslikni bashorat qiluvchi **logistik regressiya** (sigmoid, gradient tushish) |
| `02_yakuniy_bahoni_bashorat_qilish.py` | Davomat, mustaqil ish va oraliq nazorat bo'yicha yakuniy bahoni bashorat qiluvchi **chiziqli regressiya** |
| `03_spam_xabarlarni_tozalash.py` | SMS matnlarini oldindan tozalash: kichik harf, havolalarni `_URL_`, sonlarni `_NUMBER_` bilan almashtirish |
| `04_mijozlarni_segmentlash_dbscan.py` | Yosh, daromad va xarajat bo'yicha mijozlarni **DBSCAN** bilan segmentlash |
| `05_matnlar_kosinus_oxshashligi.py` | Hujjatlarni so'z chastotasi vektorlariga aylantirib, eng farqli juftlikni kosinus o'xshashlik bilan topish |
| `06_chiziqli_qobiq_asosida_tasniflash.py` | Yangi obyektni sinflarning chiziqli qobig'iga masofasi bo'yicha tasniflash |

## O'rnatilgan tizimlar
Papka: [Ornatilgan_tizimlar](Ornatilgan_tizimlar). Fan doirasida klasterlash va klassifikatsiya algoritmlari qayta ishlatilgan.

| Fayl | Nima qiladi |
|---|---|
| `01_K_means/k_means.py` | K-means klasterlash (5-semestrdagi `k_means_noldan.py` bilan bir xil) |
| `02_KNN/knn_optimal_k.py` | KNN, optimal `k` ni tanlash (Mashinali o'qitish 1-topshirig'i bilan bir xil) |

## Dasturlash texnologiyalari
Papka: [Dasturlash_texnologiyalari/LearningCenter](Dasturlash_texnologiyalari/LearningCenter). SI fani emas.

**ASP.NET Core** (Razor Pages, .NET 10) da yozilgan o'quv markazi veb-ilovasi. Unda kurslar, kursga yozilish va to'lovlar bor, ro'yxatdan o'tish va kirish ASP.NET Identity orqali ishlaydi. Admin panelda kurslarni boshqarish va statistika bor. Ma'lumotlar bazasi: Entity Framework Core + SQL Server LocalDB.

```bash
cd Dasturlash_texnologiyalari/LearningCenter/LearningCenter
dotnet ef database update
dotnet run
```

`bin/`, `obj/` va `.vs/` papkalari repoga kiritilmagan, ular build vaqtida qayta yaratiladi.
