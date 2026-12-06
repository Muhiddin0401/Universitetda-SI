import 'package:faollik_monitoring/l10n/t.dart';
import 'package:faollik_monitoring/models/activity_entry.dart';
import 'package:faollik_monitoring/models/activity_type.dart';
import 'package:faollik_monitoring/utils/calc.dart';
import 'package:faollik_monitoring/utils/format.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  const uz = T(AppLang.uz);
  const ru = T(AppLang.ru);

  group('Calc', () {
    test('BMI to\'g\'ri hisoblanadi', () {
      expect(Calc.bmi(70, 175), closeTo(22.86, 0.01));
      expect(Calc.bmiCategory(22.86, uz), 'Me\'yorda');
      expect(Calc.bmiCategory(17, uz), 'Vazn yetishmasligi');
      expect(Calc.bmiCategory(27, uz), 'Ortiqcha vazn');
      expect(Calc.bmiCategory(32, uz), 'Semizlik');
    });

    test('BMI rus tilida', () {
      expect(Calc.bmiCategory(22.86, ru), 'Норма');
    });

    test('MET bo\'yicha kaloriya', () {

      expect(Calc.activityCalories(3.5, 70, 60), closeTo(245, 0.001));
    });

    test('Qadam bo\'yicha masofa', () {

      expect(Calc.distanceKm(10000, 170), closeTo(7.055, 0.01));
    });
  });

  group('format', () {
    test('formatInt', () {
      expect(formatInt(0), '0');
      expect(formatInt(999), '999');
      expect(formatInt(1000), '1 000');
      expect(formatInt(12345), '12 345');
      expect(formatInt(1234567), '1 234 567');
    });

    test('dayKey', () {
      expect(dayKey(DateTime(2026, 3, 5)), '2026-03-05');
    });
  });

  group('Til', () {
    test('T tanlangan tilni qaytaradi', () {
      expect(uz('salom', 'привет'), 'salom');
      expect(ru('salom', 'привет'), 'привет');
    });

    test('hafta kuni nomlari ikkala tilda', () {
      final d = DateTime(2026, 11, 24);
      expect(weekdayLong(d, uz), isNot(weekdayLong(d, ru)));
    });
  });

  group('ActivityEntry', () {
    test('Map aylanishi', () {
      final e = ActivityEntry(
        id: '1',
        type: ActivityType.cycling,
        minutes: 45,
        calories: 300.5,
        distanceKm: 12.3,
        date: DateTime(2026, 11, 24, 8, 30),
        note: 'Ertalabki',
        source: ActivitySource.gps,
      );
      final back = ActivityEntry.fromMap(e.toMap('u1'));
      expect(back.type, ActivityType.cycling);
      expect(back.minutes, 45);
      expect(back.calories, 300.5);
      expect(back.distanceKm, 12.3);
      expect(back.date, e.date);
      expect(back.note, 'Ertalabki');
      expect(back.source, ActivitySource.gps);
    });

    test('GPS qo\'llab-quvvatlaydigan turlar', () {
      expect(ActivityType.cycling.supportsGps, isTrue);
      expect(ActivityType.swimming.supportsGps, isFalse);
    });
  });
}
