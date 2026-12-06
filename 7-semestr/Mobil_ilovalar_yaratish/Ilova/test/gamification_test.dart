import 'package:faollik_monitoring/l10n/t.dart';
import 'package:faollik_monitoring/models/achievement.dart';
import 'package:faollik_monitoring/models/reminder.dart';
import 'package:faollik_monitoring/models/user_profile.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  const uz = T(AppLang.uz);

  group('levelFor', () {
    test('0 XP — 1-daraja', () {
      final l = levelFor(0);
      expect(l.level, 1);
      expect(l.levelStartXp, 0);
      expect(l.nextLevelXp, 100);
      expect(l.progress, 0);
    });

    test('100 XP — 2-daraja', () {
      final l = levelFor(100);
      expect(l.level, 2);
      expect(l.levelStartXp, 100);
      expect(l.nextLevelXp, 400);
    });

    test('99 XP hali 1-daraja, progress ~1', () {
      final l = levelFor(99);
      expect(l.level, 1);
      expect(l.progress, closeTo(0.99, 0.001));
    });

    test('juda katta XP unvon ro\'yxatidan chiqib ketmaydi', () {
      expect(levelTitle(levelFor(1000000).level, uz), 'Afsona');
    });
  });

  group('buildAchievements', () {
    final profile = UserProfile.defaults();

    test('bo\'sh statistikada hech narsa ochilmaydi', () {
      final list = buildAchievements(const AllTimeStats(), profile, uz);
      expect(list.where((a) => a.unlocked), isEmpty);
    });

    test('1000 qadam "Birinchi qadamlar"ni ochadi', () {
      final list = buildAchievements(
        const AllTimeStats(totalSteps: 1000),
        profile,
        uz,
      );
      expect(list.firstWhere((a) => a.id == 'first_steps').unlocked, isTrue);
    });

    test('progress 0..1 oralig\'ida qoladi', () {
      final list = buildAchievements(
        const AllTimeStats(totalSteps: 5000000, totalDistanceKm: 9999),
        profile,
        uz,
      );
      for (final a in list) {
        expect(a.progress, inInclusiveRange(0, 1));
      }
    });

    test('XP hisobi', () {
      const s = AllTimeStats(totalSteps: 10000, totalMinutes: 30);
      final list = buildAchievements(s, profile, uz);
      final unlocked = list.where((a) => a.unlocked).length;
      expect(computeXp(s, list), 100 + 30 + unlocked * 50);
    });
  });

  group('UserProfile / Reminder', () {
    test('profil Map aylanishi', () {
      final p = UserProfile.defaults().copyWith(
        name: 'Ali',
        stepGoal: 8000,
        distanceGoalKm: 4.5,
        completed: true,
      );
      final back = UserProfile.fromMap(p.toMap('u1'));
      expect(back.name, 'Ali');
      expect(back.stepGoal, 8000);
      expect(back.distanceGoalKm, 4.5);
      expect(back.completed, isTrue);
    });

    test('eslatma Map aylanishi', () {
      const r = Reminder(id: 'workout', enabled: true, hour: 7, minute: 30);
      final back = Reminder.fromMap(r.toMap('u1'));
      expect(back.enabled, isTrue);
      expect(back.hour, 7);
      expect(back.minute, 30);
      expect(back.notificationId, isNot(Reminder.defaults()[1].notificationId));
    });
  });
}
