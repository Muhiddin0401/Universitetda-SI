import '../l10n/t.dart';

class Calc {
  Calc._();

  static double stepLengthM(double heightCm) => heightCm * 0.415 / 100;

  static double distanceKm(int steps, double heightCm) =>
      steps * stepLengthM(heightCm) / 1000;

  static double stepCalories(int steps, double weightKg) =>
      steps * weightKg * 0.00057;

  static double activityCalories(double met, double weightKg, int minutes) =>
      met * weightKg * minutes / 60;

  static double bmi(double weightKg, double heightCm) {
    final h = heightCm / 100;
    if (h <= 0) return 0;
    return weightKg / (h * h);
  }

  static String bmiCategory(double bmi, T t) {
    if (bmi <= 0) return '—';
    if (bmi < 18.5) return t('Vazn yetishmasligi', 'Недостаточная масса');
    if (bmi < 25) return t('Me\'yorda', 'Норма');
    if (bmi < 30) return t('Ortiqcha vazn', 'Избыточная масса');
    return t('Semizlik', 'Ожирение');
  }
}
