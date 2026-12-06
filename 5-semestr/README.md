# 5-semestr

## Sun'iy intellekt uchun matematika
Papka: [SI_uchun_matematika](SI_uchun_matematika). SI asosidagi matematik tushunchalarni kodda ko'rsatish.

| Fayl | Nima qiladi |
|---|---|
| `statistik_korsatkichlar.py` | O'rta qiymat, moda, mediana va dispersiyani kutubxonasiz hisoblash |
| `tanga_tashlash_simulyatsiyasi.py` | 10 000 marta tanga tashlash: gerb ulushi 0,5 ga yaqinlashishi (katta sonlar qonuni), grafik bilan |
| `shartli_ehtimollik.py` | Gripp va isitma jadvalidan `P(A|B)` shartli ehtimolliklarni pandas bilan topish |
| `gistogramma_va_chastota_poligoni.py` | Ma'lumotlar uchun gistogramma va chastotalar poligonini chizish |
| `matritsa_amallari_pca.py` | Transponirlash, determinant, rang, xos qiymatlar va PCA (numpy) |
| `gradient_tushish_regressiya.py` | `y = ax + b` parametrlarini gradient tushish usulida topish (uy maydoni va narxi) |
| `chiziqli_regressiya_sklearn.py` | Xuddi shu masala scikit-learn `LinearRegression` bilan |
| `perseptron.py` | Bitta neyronli perseptronni numpy bilan o'qitish |
| `k_means_noldan.py` | 2 klasterli K-means algoritmini noldan yozish va natijani chizish |
| `kitob_tavsiya_tizimi.py` | Talaba qiziqishlariga Manxetten masofasi bo'yicha eng mos kitoblarni tavsiya qilish (`OSITT.json`) |

## Pythonda sun'iy intellekt kutubxonalari
Papka: [Pythonda_SI_kutubxonalari](Pythonda_SI_kutubxonalari). Har bir faylda bir nechta kichik mashq bor. Ba'zilari izohga olingan, kerakli qismini izohdan chiqarib ishlatiladi.

| Fayl | Mavzu |
|---|---|
| `01_numpy_asoslari.py` | numpy: massiv yaratish, `reshape`, satr va ustun bo'yicha statistika, indekslash |
| `02_sklearn_preprocessing_pca_klasterlash.py` | scikit-learn: sun'iy datasetlar (`make_blobs`, `make_moons`), Z-score va Min-Max normallash, PCA (5D → 2D), KMeans va DBSCAN, perseptron va chiziqli regressiya metrikalari |
| `03_tensorflow_tensorlar.py` | TensorFlow: tensorlar yaratish, matematik amallar, `GradientTape` bilan hosila olish |
| `04_keras_modellar.py` | Keras: optimizatorlar (SGD, Adam, RMSprop), loss funksiyalari, mini-batch, oddiy va ko'p sinfli klassifikatsiya modeli |

## Bilimlar bazasini loyihalash
Papka: [Bilimlar_bazasini_loyihalash](Bilimlar_bazasini_loyihalash). Bilimlarni ifodalash modellari: produksion qoidalar va semantik tarmoq.

| Fayl | Nima qiladi |
|---|---|
| `ekspert_tizim_harbiy_qabul.py` | Nomzodning ko'nikmalariga qarab qo'shin turini tavsiya qiladigan ekspert tizim (tkinter GUI). Qoidalar `Harbiy_SQ.json`da |
| `ekspert_tizim_harbiy_qabul_v2.py` | Xuddi shu ekspert tizimning yaxshilangan versiyasi |
| `produksion_model_sinf_tanlash.py` | "Agar ... bo'lsa, ..." qoidalari bilan o'quvchiga sinf turini (oddiy, maxsus, sport, til) tanlash |
| `semantik_tarmoq_konsol.py` | `sematik.json`dagi semantik tarmoq tugunlari va munosabatlarini chiqarish |
| `semantik_tarmoq_gui.py` | Semantik tarmoqda meros orqali munosabatlarni qidiruvchi GUI (harbiy qurollar mavzusi) |
| `*_qoidalari.txt`, `semantik_tarmoq_munosabatlari.txt` | Bilimlar bazasining matn ko'rinishi |

## Operatsion tizimlar
Papka: [Operatsion_tizimlar](Operatsion_tizimlar). SI fani emas. C++ va **Windows API** bilan oqimlar va jarayonlarni boshqarish.

| Papka | Mavzu |
|---|---|
| `1_2-topshiriq` | Oqim yaratish (`CreateThread`), oqimni to'xtatish va davom ettirish (`SuspendThread`, `ResumeThread`), jarayon yaratish |
| `3_4-topshiriq` | Jarayonlar: `CreateProcess` bilan bola jarayonni ishga tushirish, argument uzatish, `TerminateProcess` bilan tugatish. `proc*.cpp` — bola jarayon dasturlari |
| `6-topshiriq` | Kritik seksiya (`CRITICAL_SECTION`) bilan oqimlarni sinxronlash |
| `8-topshiriq(EVENT)` | Hodisalar (`CreateEvent`) orqali oqimlar o'rtasida signal berish |
| `9-topshiriq(Semafor)` | Semaforlar (`CreateSemaphore`) bilan sinxronlash |
| `10-topshiriq` | `Interlocked*` funksiyalari, ishlab chiqaruvchi va iste'molchi masalasi |

Bitta `.cpp` faylda bir nechta kichik topshiriq bor, ular izoh bilan ajratilgan. Kerakli qismi izohdan chiqarib kompilyatsiya qilinadi. Kompilyatsiya qilingan `.exe` fayllar repoga kiritilmagan. `3_4-topshiriq`dagi dasturlar `proc.exe`, `proc2.exe` kabi fayllarni ishga tushiradi, shuning uchun avval `proc*.cpp` fayllarni kompilyatsiya qiling. Faqat Windows'da ishlaydi.

## Bulutli hisoblash
Papka: [Bulutli_hisoblash](Bulutli_hisoblash). SI fani emas. Bu fandan faqat ikkita kichik Python mashqi saqlangan. Ular Git bilan ishlashni o'rganishda ishlatilgan: papkada alohida Git repozitoriysi bor edi.

| Fayl | Nima qiladi |
|---|---|
| `matritsa_qismlari_yigindisi.py` | Matritsaning diagonallar bilan ajratilgan qismlari yig'indisi |
| `sanoq_sistemalari.py` | O'nlik sonni 2, 8 va 16-lik sanoq sistemalariga o'tkazish |
