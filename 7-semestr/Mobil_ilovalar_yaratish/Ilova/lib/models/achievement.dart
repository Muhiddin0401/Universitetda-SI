import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../l10n/t.dart';
import '../utils/format.dart';
import 'user_profile.dart';

class AllTimeStats {
  const AllTimeStats({
    this.totalSteps = 0,
    this.bestDaySteps = 0,
    this.totalDistanceKm = 0,
    this.totalCalories = 0,
    this.totalMinutes = 0,
    this.longestStreak = 0,
    this.activityCount = 0,
    this.activityTypes = 0,
    this.bestWaterGlasses = 0,
  });

  final int totalSteps;
  final int bestDaySteps;
  final double totalDistanceKm;
  final double totalCalories;
  final int totalMinutes;
  final int longestStreak;
  final int activityCount;
  final int activityTypes;
  final int bestWaterGlasses;
}

class Achievement {
  const Achievement({
    required this.id,
    required this.title,
    required this.description,
    required this.icon,
    required this.progress,
    required this.progressText,
  });

  final String id;
  final String title;
  final String description;
  final IconData icon;

  final double progress;
  final String progressText;

  bool get unlocked => progress >= 1;
}

String _n(num v) => v is int ? formatInt(v) : formatDouble(v.toDouble(), 1);

Achievement _a(
  String id,
  String title,
  String description,
  IconData icon,
  num value,
  num target,
) {
  final p = target <= 0 ? 0.0 : (value / target).toDouble();
  return Achievement(
    id: id,
    title: title,
    description: description,
    icon: icon,
    progress: math.min(1.0, math.max(0.0, p)),
    progressText: '${_n(value)} / ${_n(target)}',
  );
}

List<Achievement> buildAchievements(
  AllTimeStats s,
  UserProfile profile,
  T t,
) {
  return [
    _a(
      'first_steps',
      t('Birinchi qadamlar', 'Первые шаги'),
      t('Jami 1 000 qadam tashlang', 'Пройдите 1 000 шагов в сумме'),
      Icons.directions_walk,
      s.totalSteps,
      1000,
    ),
    _a(
      'goal_day',
      t('Maqsad bajarildi', 'Цель выполнена'),
      t('Kunlik qadam maqsadiga erishing', 'Достигните дневной цели по шагам'),
      Icons.track_changes,
      s.longestStreak,
      1,
    ),
    _a(
      'ten_k',
      t('10 000 qadam kuni', 'День на 10 000 шагов'),
      t('Bir kunda 10 000 qadam tashlang',
          'Пройдите 10 000 шагов за один день'),
      Icons.flag,
      s.bestDaySteps,
      10000,
    ),
    _a(
      'streak3',
      t('3 kunlik seriya', 'Серия 3 дня'),
      t('Maqsadni ketma-ket 3 kun bajaring', 'Выполняйте цель 3 дня подряд'),
      Icons.local_fire_department,
      s.longestStreak,
      3,
    ),
    _a(
      'streak7',
      t('Haftalik seriya', 'Недельная серия'),
      t('Maqsadni ketma-ket 7 kun bajaring', 'Выполняйте цель 7 дней подряд'),
      Icons.whatshot,
      s.longestStreak,
      7,
    ),
    _a(
      'workouts5',
      t('Mashqchi', 'Спортсмен'),
      t('5 ta mashq qo\'shing', 'Добавьте 5 тренировок'),
      Icons.fitness_center,
      s.activityCount,
      5,
    ),
    _a(
      'workouts25',
      t('Sport ishqibozi', 'Любитель спорта'),
      t('25 ta mashq qo\'shing', 'Добавьте 25 тренировок'),
      Icons.sports_gymnastics,
      s.activityCount,
      25,
    ),
    _a(
      'variety',
      t('Xilma-xillik', 'Разнообразие'),
      t('4 xil turdagi mashq bajaring', 'Попробуйте 4 вида тренировок'),
      Icons.shuffle,
      s.activityTypes,
      4,
    ),
    _a(
      'km50',
      t('50 km', '50 км'),
      t('Jami 50 km masofa bosib o\'ting', 'Пройдите 50 км в сумме'),
      Icons.route,
      s.totalDistanceKm,
      50,
    ),
    _a(
      'km200',
      t('200 km', '200 км'),
      t('Jami 200 km masofa bosib o\'ting', 'Пройдите 200 км в сумме'),
      Icons.landscape,
      s.totalDistanceKm,
      200,
    ),
    _a(
      'kcal',
      t('Kaloriya yoquvchi', 'Сжигатель калорий'),
      t('Jami 5 000 kkal sarflang', 'Сожгите 5 000 ккал в сумме'),
      Icons.bolt,
      s.totalCalories,
      5000,
    ),
    _a(
      'water',
      t('Suv ichuvchi', 'Водный баланс'),
      t('Bir kunda 8 stakan suv iching', 'Выпейте 8 стаканов воды за день'),
      Icons.water_drop,
      s.bestWaterGlasses,
      8,
    ),
    _a(
      'steps100k',
      t('100 000 qadam', '100 000 шагов'),
      t('Jami 100 000 qadam tashlang', 'Пройдите 100 000 шагов в сумме'),
      Icons.emoji_events,
      s.totalSteps,
      100000,
    ),
  ];
}

int computeXp(AllTimeStats s, List<Achievement> achievements) {
  final unlocked = achievements.where((a) => a.unlocked).length;
  return s.totalSteps ~/ 100 + s.totalMinutes + unlocked * 50;
}

class LevelInfo {
  const LevelInfo({
    required this.level,
    required this.xp,
    required this.levelStartXp,
    required this.nextLevelXp,
  });

  final int level;
  final int xp;
  final int levelStartXp;
  final int nextLevelXp;

  double get progress {
    final span = nextLevelXp - levelStartXp;
    if (span <= 0) return 0;
    return math.min(1.0, math.max(0.0, (xp - levelStartXp) / span));
  }
}

LevelInfo levelFor(int xp) {
  final safe = math.max(0, xp);
  final level = math.sqrt(safe / 100).floor() + 1;
  return LevelInfo(
    level: level,
    xp: safe,
    levelStartXp: 100 * (level - 1) * (level - 1),
    nextLevelXp: 100 * level * level,
  );
}

String levelTitle(int level, T t) {
  final titles = [
    t('Yangi boshlovchi', 'Новичок'),
    t('Sayr qiluvchi', 'Прогуливающийся'),
    t('Faol', 'Активный'),
    t('Sportchi', 'Спортсмен'),
    t('Chempion', 'Чемпион'),
    t('Afsona', 'Легенда'),
  ];
  return titles[math.min(level - 1, titles.length - 1)];
}
