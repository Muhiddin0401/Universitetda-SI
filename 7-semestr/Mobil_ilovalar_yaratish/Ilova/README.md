# Jismoniy faollik monitoringi (Flutter / Dart)

Foydalanuvchining kunlik jismoniy faolligini kuzatuvchi offline mobil ilova
(Android; iOS ixtiyoriy). Til: **ruscha va o'zbekcha** (almashtirish mumkin).

## Talablarga muvofiqlik

| Talab | Amalga oshirilishi |
|---|---|
| Qadam sanash | `pedometer` (qurilma datchigi) + akselerometr zaxira usuli (`sensors_plus`) |
| Mashqlarni qayd etish | "Funksiyalar → Mashqlar": tur, davomiylik, masofa, sana, izoh |
| Masofa | qadam × qadam uzunligi + GPS (`geolocator`) |
| Kunlik / haftalik / oylik statistika | "Tarix → Statistika": Kun / Hafta / Oy, `fl_chart` grafigi |
| Maqsad belgilash | "Funksiyalar → Maqsadlar": qadam, vaqt, kaloriya, masofa |
| Eslatmalar | "Funksiyalar → Eslatmalar": kunlik lokal bildirishnomalar |
| Datchiklar | akselerometr, GPS |
| Saqlash | `sqflite` (SQLite), to'liq offline, barcha ma'lumot qurilmada |
| Arxitektura | `lib/models`, `lib/screens`, `lib/widgets`, `lib/db` (+ `providers`, `services`, `utils`, `l10n`) |
| Dizayn | Material 3, kunduzgi / tungi / tizim rejimi |
| Ekranlar | Bosh sahifa, Asosiy funksiyalar, Tarix+grafik+statistika, Sozlamalar (yon menyuda) |
| Til | Rus (standart) va O'zbek |

Qo'shimcha: daraja/XP va yutuqlar, suv hisoblagichi, kun maslahati,
lokal hisoblar (parol tuz bilan SHA-256 xeshlanadi).

## Ma'lumotlar bazasi (sqflite)

`accounts`, `settings`, `profiles`, `activities`, `daily_stats`, `step_state`,
`reminders`. Hisob o'chirilsa, bog'liq ma'lumotlar `ON DELETE CASCADE` bilan o'chadi.

## Ishga tushirish

```bash
cd C:\dev\MIY\Ilova
flutter pub get
flutter run            # telefon yoki emulyator
flutter test
```

Eslatma: `sqflite` veb-brauzerda ishlamaydi — faqat Android/iOS (telefon yoki emulyator).

### Android sozlamalari

`android/app/src/main/AndroidManifest.xml` — ruxsatlar (jismoniy faollik, joylashuv,
bildirishnomalar) va eslatma qabul qilgichlari; `android/app/build.gradle.kts` —
`coreLibraryDesugaring` yoqilgan.

### Emulyatorda sinash

- Qadam: datchik bo'lmasa, ilova akselerometrga o'tadi (Extended controls → Virtual sensors).
- GPS: Extended controls → Location → marshrut (route) yuborish.

## Cheklovlar

- GPS faqat ilova ochiq va ekran yoqilgan paytda kuzatadi (fon xizmati yo'q).
- Eslatmalar aniq vaqtda emas, taxminan (Android energiya tejash tufayli) kelishi mumkin.
- Akselerometr bilan qadam sanash taxminiy.
