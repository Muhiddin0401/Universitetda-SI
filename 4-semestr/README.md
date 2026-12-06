# 4-semestr

## Sun'iy intellekt asoslari
Papka: [Suniy_intellekt_asoslari](Suniy_intellekt_asoslari)

| Topshiriq | Fayl | Nima qiladi |
|---|---|---|
| 1. X va O o'yini | `01_X_va_O_oyini/x_va_o_ikki_oyinchi.py` | Ikki kishi konsolda o'ynaydigan krestik-nolik |
| | `01_X_va_O_oyini/x_va_o_minimax.py` | Kompyuter **minimax** algoritmi bilan o'ynaydi, ya'ni yutqazmaydi |
| 2. Qaror daraxti | `02_qaror_daraxti/qaror_daraxti.py` | `qarorlar_daraxti.json`dagi daraxt bo'yicha savol berib, foydalanuvchini natijaga olib boradi |
| 3. Genetik algoritm | `03_genetik_algoritm/genetik_algoritm.py` | `a + 2b + 3c + 4d = 30` tenglamani tanlash, chatishtirish va mutatsiya orqali yechadi |
| 4. Sun'iy hayot | `04_suniy_hayot/animatlar_konsol.py` | Animatlar (ovqat izlovchi agentlar) va ularni ovlovchi antianimatlar simulyatsiyasi, konsolda |
| | `04_suniy_hayot/quyon_va_tulki_pygame.py` | Xuddi shu g'oya: quyon va tulki ekotizimi, pygame grafikasi bilan |
| 5. Sun'iy neyron tarmoqlari | `05_suniy_neyron_tarmoqlari/raqam_tanish_5x5_noldan.py` | 5x5 matritsadagi raqamni tanuvchi neyron tarmoq, kutubxonasiz (sigmoid, backpropagation) |
| | `05_suniy_neyron_tarmoqlari/mnist_raqam_tanish_keras.py` | MNIST qo'lyozma raqamlarini Keras bilan tanish |

## Python dasturlash tili
Papka: [Python_dasturlash_tili](Python_dasturlash_tili). Tilning asoslari va OOP bo'yicha amaliy topshiriqlar (variant: 10).

| № | Fayl | Mavzu va vazifa |
|---|---|---|
| 1.1 | `01_1_ifoda_qiymatini_hisoblash.py` | Matematik ifoda qiymatini `math` bilan hisoblash |
| 1.2 | `01_2_uchburchak_tomonlarini_hisoblash.py` | Ichki aylana radiusi va burchaklardan uchburchak tomonlarini topish |
| 2.1 | `02_1_tarmoqlanuvchi_funksiya.py` | `if/elif/else`: bo'lakli funksiya |
| 2.2 | `02_2_raqamlar_takrorlanishi.py` | Uch xonali sonda bir xil raqamlar bor-yo'qligi |
| 2.3 | `02_3_oydagi_kunlar_soni.py` | `match-case`: oydagi kunlar soni |
| 3.1 | `03_1_turli_raqamlar_soni.py` | `for`: sondagi turli raqamlar soni |
| 3.2 | `03_2_trapetsiya_integrali.py` | `while`: trapetsiya usulida integral hisoblash |
| 4 | `04_trapetsiya_integrali_funksiya.py` | Funksiyalar: trapetsiya integrali (3.2 bilan bir xil kod) |
| 5 | `05_chebyshev_kophadi.py` | Vektorlar: Chebyshev ko'phadi koeffitsiyentlarini rekursiv topish |
| 6 | `06_matritsa_satr_maksimumlari.py` | Matritsa satrlarining eng katta elementlari |
| 7 | `07_sehrli_kvadratni_tekshirish.py` | Statik massiv: 9x9 matritsa sehrli kvadratmi |
| 8 | `08_taqdir_hazili_json.py` | Strukturalar: `08_shaxslar.json`dan manzili bir xil, shahri boshqa odamlarni topish |
| 9 | `09_sanoq_sistemalari_inkapsulatsiya.py` | Inkapsulatsiya: sonni 2, 8, 16-lik sanoq sistemalariga o'tkazuvchi sinf |
| 10 | `10_vorislik_son_formatlari.py` | Vorislik: haqiqiy sonni 10, 2, 8 va 16-lik sanoq sistemalarida chiqaruvchi sinflar ierarxiyasi |
| 11 | `11_operatorni_qayta_yuklash.py` | Operatorni qayta yuklash (`__add__`) bilan satr sinfi |
| 12 | `12_polimorfizm_soliq_hisoblash.py` | Polimorfizm: daromad solig'ini oddiy va imtiyozli toifalar uchun hisoblash |
| 13 | `13_postfiks_ifoda.py` | Satrlar: infiks ifodani postfiks ko'rinishga o'tkazish (stek yordamida) |
| + | `14_sehrli_kvadrat_yaratish.py` | Qo'shimcha: toq o'lchamli sehrli kvadratni Siam usulida yaratish |

## Kompyuter tarmoqlari
Papka: [Kompyuter_tarmoqlari](Kompyuter_tarmoqlari). SI fani emas.

Dars va amaliyotlarda **Cisco Packet Tracer**da qurilgan tarmoq sxemalari (`.pkt`). `2-maruza.txt` faylida tarmoq qurishning asosiy tamoyillari bo'yicha ma'ruza konspekti bor. `.pkt` fayllarni ochish uchun Cisco Packet Tracer kerak.

## Web ilovalar yaratish
Papka: [Web_ilovalar_yaratish/Kurs_ishi_Django](Web_ilovalar_yaratish/Kurs_ishi_Django). SI fani emas.

Kurs ishi: universitet uchun **Django** sayti. Unda login sahifasi, bosh sahifa, yangiliklar va bir nechta sahifa shablonlari (HTML5 UP shabloni asosida) bor.

```bash
cd Web_ilovalar_yaratish/Kurs_ishi_Django
pip install django
python manage.py migrate
python manage.py runserver
```

Eslatma: bu o'quv loyihasi. `config/settings.py`dagi `SECRET_KEY` va `app/views.py`dagi login tekshiruvi (`admin` / `123`) ochiq yozilgan. Haqiqiy loyihada ular muhit o'zgaruvchilariga olinadi. `db.sqlite3` bazasi repoga kiritilmagan, uni `migrate` buyrug'i yaratadi.

## Ehtimollik va statistika
Bu fan bo'yicha saqlangan kod yo'q, papkada faqat bo'sh fayl bor edi. Fanning mavzulari (tanga tashlash, shartli ehtimollik, statistik ko'rsatkichlar) 5-semestrdagi [SI uchun matematika](../5-semestr/SI_uchun_matematika) topshiriqlarida qo'llangan.
