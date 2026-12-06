# Universitetda o'rganganlarim — Sun'iy intellekt yo'nalishi

Bu repoda universitetda **Sun'iy intellekt** yo'nalishida o'qish davomida (4–7-semestrlar) yozgan kodlarim va topshiriqlarim jamlangan. Ko'pchilik algoritmlar (KNN, K-means, DBSCAN, perseptron, backpropagation, Q-learning, TF-IDF va boshqalar) tayyor kutubxonasiz, **noldan** yozilgan. Maqsad ularning ichki ishlashini tushunish edi.

## Asosiy ishlar

| Ish | Qisqacha | Joyi |
|---|---|---|
| Q-learning robot | Labirintda yo'l topishni o'rganadigan agent, pygame vizualizatsiyasi | [6-semestr/Individual_loyiha](6-semestr/Individual_loyiha) |
| O'zbekcha NER | Matndan shaxs, joy, tashkilot, sana va pul miqdorini ajratuvchi GUI dastur | [6-semestr/Tabiiy_tilga_ishlov_berish/06_NER](6-semestr/Tabiiy_tilga_ishlov_berish/06_NER) |
| O'zbek Vikipediya korpusi | Wikipedia dumpidan toza korpus, Word2Vec/FastText, matnlarni klasterlash | [6-semestr/Tabiiy_tilga_ishlov_berish](6-semestr/Tabiiy_tilga_ishlov_berish) |
| DBSCAN (numpy) | To'liq, hujjatlashtirilgan DBSCAN implementatsiyasi | [6-semestr/Mashinali_oqitish/DBSCAN_toliq_versiya](6-semestr/Mashinali_oqitish/DBSCAN_toliq_versiya) |
| Noldan ML modellar | Logistik regressiya, chiziqli regressiya, DBSCAN — real ma'lumotlarda | [6-semestr/Amaliyot](6-semestr/Amaliyot) |
| Backpropagation | Bir yashirin qatlamli neyron tarmoq, faqat numpy | [7-semestr/Neyron_tarmoqlar](7-semestr/Neyron_tarmoqlar) |
| Ekspert tizim | Produksion qoidalar va semantik tarmoq asosidagi tkinter dasturlari | [5-semestr/Bilimlar_bazasini_loyihalash](5-semestr/Bilimlar_bazasini_loyihalash) |
| Mobil ilova | Jismoniy faollik monitoringi (Flutter, sqflite) | [7-semestr/Mobil_ilovalar_yaratish/Ilova](7-semestr/Mobil_ilovalar_yaratish/Ilova) |

## Semestrlar bo'yicha

| Semestr | Fanlar |
|---|---|
| [4-semestr](4-semestr) | Sun'iy intellekt asoslari, Python dasturlash tili, Kompyuter tarmoqlari, Web ilovalar yaratish (Django kurs ishi), Ehtimollik va statistika |
| [5-semestr](5-semestr) | Sun'iy intellekt uchun matematika, Pythonda SI kutubxonalari, Bilimlar bazasini loyihalash, Operatsion tizimlar (C++/WinAPI), Bulutli hisoblash |
| [6-semestr](6-semestr) | Mashinali o'qitish, Tabiiy tilga ishlov berish, Individual loyiha (Q-learning), Amaliyot, O'rnatilgan tizimlar, Dasturlash texnologiyalari (ASP.NET) |
| [7-semestr](7-semestr) | Neyron tarmoqlar, Berilganlarni intellektual tahlili, Tabiiy tilga ishlov berish, Kriptografiya, Mobil ilovalar yaratish (Flutter) |
| [Robocontest](Robocontest) | robocontest.uz saytida qabul qilingan 99 ta algoritmik masala yechimi (Python, C++) |

Har bir semestr papkasida o'z README fayli bor: unda har bir topshiriq nima haqida ekani yozilgan.

## Texnologiyalar

- **Python:** numpy, pandas, matplotlib, scikit-learn, scipy, TensorFlow/Keras, gensim, sentence-transformers, pygame, tkinter
- **NLP:** tokenizatsiya, n-gramlar, TF-IDF, kosinus o'xshashlik, Word2Vec/FastText, NER, matnlarni klasterlash
- **Boshqa:** Django, C++ (WinAPI: oqimlar, jarayonlar, sinxronizatsiya), C# (ASP.NET Core, EF Core), Dart/Flutter, Cisco Packet Tracer

## Ishga tushirish

```bash
pip install -r requirements.txt
cd "6-semestr/Individual_loyiha"
python q_learning_labirint_robot.py
```

Har bir skript o'z papkasidan ishga tushiriladi, chunki ma'lumot fayllari nisbiy yo'l bilan o'qiladi.

## Repoga kiritilmagan fayllar

GitHub fayl hajmiga cheklov qo'yadi, ba'zi materiallar esa mualliflik huquqi bilan himoyalangan. Shuning uchun quyidagilar repoga kiritilmagan:

- **O'zbek Vikipediya dumpi va undan olingan korpus** (~800 MB). Bu fayllarsiz 6-semestr NLP'ning 2-, 3- va 4-topshiriqlari ishlamaydi. Ularni qanday tiklash [6-semestr README](6-semestr/README.md#tabiiy-tilga-ishlov-berish)'da yozilgan.
- **Kitoblarning PDF fayllari va ulardan olingan matnlar** (mualliflik huquqi sababli)
- Virtual muhitlar (`venv`), IDE sozlamalari, kompilyatsiya natijalari (`.exe`, `build/`, `bin/`, `obj/`) va topshirish uchun qilingan `.zip` arxivlar
