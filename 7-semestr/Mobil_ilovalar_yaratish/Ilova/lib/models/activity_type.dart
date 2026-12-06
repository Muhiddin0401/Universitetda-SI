import 'package:flutter/material.dart';

import '../l10n/t.dart';

enum ActivityType {
  walking,
  running,
  cycling,
  swimming,
  gym,
  yoga,
  football,
  other,
}

extension ActivityTypeInfo on ActivityType {
  String label(T t) => switch (this) {
        ActivityType.walking => t('Yurish', 'Ходьба'),
        ActivityType.running => t('Yugurish', 'Бег'),
        ActivityType.cycling => t('Velosiped', 'Велосипед'),
        ActivityType.swimming => t('Suzish', 'Плавание'),
        ActivityType.gym => t('Zal / kuch mashqlari', 'Зал / силовые'),
        ActivityType.yoga => t('Yoga / cho\'zilish', 'Йога / растяжка'),
        ActivityType.football => t('Futbol', 'Футбол'),
        ActivityType.other => t('Boshqa', 'Другое'),
      };

  IconData get icon => switch (this) {
        ActivityType.walking => Icons.directions_walk,
        ActivityType.running => Icons.directions_run,
        ActivityType.cycling => Icons.directions_bike,
        ActivityType.swimming => Icons.pool,
        ActivityType.gym => Icons.fitness_center,
        ActivityType.yoga => Icons.self_improvement,
        ActivityType.football => Icons.sports_soccer,
        ActivityType.other => Icons.bolt,
      };

  double get met => switch (this) {
        ActivityType.walking => 3.5,
        ActivityType.running => 9.8,
        ActivityType.cycling => 7.5,
        ActivityType.swimming => 8.0,
        ActivityType.gym => 5.0,
        ActivityType.yoga => 2.5,
        ActivityType.football => 7.0,
        ActivityType.other => 4.0,
      };

  bool get stepBased =>
      this == ActivityType.walking || this == ActivityType.running;

  bool get supportsGps =>
      this == ActivityType.walking ||
      this == ActivityType.running ||
      this == ActivityType.cycling;
}
