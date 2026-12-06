import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../models/achievement.dart';
import '../providers/app_state.dart';
import '../services/step_service.dart';
import '../utils/format.dart';
import '../utils/tips.dart';
import '../widgets/manual_steps_dialog.dart';
import '../widgets/progress_ring.dart';
import '../widgets/stat_tile.dart';
import '../widgets/water_card.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key, required this.onOpenFunctions});

  final VoidCallback onOpenFunctions;

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final app = context.watch<AppState>();
    final theme = Theme.of(context);
    final now = DateTime.now();

    if (app.loading) {
      return const Center(child: CircularProgressIndicator());
    }

    final steps = app.stepsOn(now);
    final goal = app.profile.stepGoal;
    final progress = goal <= 0 ? 0.0 : steps / goal;
    final minutes = app.minutesOn(now);
    final minutesGoal = app.profile.minutesGoal;
    final minutesProgress = minutesGoal <= 0 ? 0.0 : minutes / minutesGoal;
    final name = app.profile.name.trim();

    final stats = app.allTime;
    final level = levelFor(
      computeXp(stats, buildAchievements(stats, app.profile, t)),
    );
    final greet = greetingFor(now, t);

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 8, 16, 24),
      children: [
        Text(
          name.isEmpty ? '$greet!' : '$greet, $name!',
          style: theme.textTheme.headlineSmall
              ?.copyWith(fontWeight: FontWeight.bold),
        ),
        Text(
          formatDateWithWeekday(now, t),
          style: theme.textTheme.bodyMedium
              ?.copyWith(color: theme.colorScheme.onSurfaceVariant),
        ),
        const SizedBox(height: 12),
        _LevelCard(level: level),
        const SizedBox(height: 8),
        _SensorBanner(app: app),
        const SizedBox(height: 8),
        Center(
          child: ProgressRing(
            progress: progress,
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Icon(Icons.directions_walk, size: 32),
                Text(
                  formatInt(steps),
                  style: theme.textTheme.displaySmall
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
                Text(
                  '${t('maqsad', 'цель')}: ${formatInt(goal)} ${t('qadam', 'шагов')}',
                  style: theme.textTheme.bodyMedium,
                ),
                Text(
                  '${(progress * 100).clamp(0, 999).toStringAsFixed(0)}%',
                  style: theme.textTheme.titleMedium?.copyWith(
                    color: theme.colorScheme.primary,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
        ),
        const SizedBox(height: 8),
        Center(
          child: TextButton.icon(
            onPressed: () async {
              final state = context.read<AppState>();
              final v = await ManualStepsDialog.show(context);
              if (v != null) await state.addManualSteps(v);
            },
            icon: const Icon(Icons.edit_outlined),
            label: Text(t('Qadamni qo\'lda kiritish', 'Ввести шаги вручную')),
          ),
        ),
        const SizedBox(height: 8),
        Row(
          children: [
            Expanded(
              child: StatTile(
                icon: Icons.route,
                label: t('Masofa', 'Расстояние'),
                value: formatDouble(app.distanceKmOn(now), 2),
                unit: t('km', 'км'),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: StatTile(
                icon: Icons.local_fire_department,
                label: t('Kaloriya', 'Калории'),
                value: formatInt(app.caloriesOn(now).round()),
                unit: t('kkal', 'ккал'),
                color: Colors.deepOrange,
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: StatTile(
                icon: Icons.timer_outlined,
                label: t('Faol vaqt', 'Активность'),
                value: formatInt(minutes),
                unit: t('daqiqa', 'мин'),
                color: Colors.blue,
              ),
            ),
          ],
        ),
        const SizedBox(height: 16),
        Text(t('Faol vaqt maqsadi', 'Цель по времени активности'),
            style: theme.textTheme.titleSmall),
        const SizedBox(height: 6),
        ClipRRect(
          borderRadius: BorderRadius.circular(8),
          child: LinearProgressIndicator(
            value: minutesProgress.clamp(0.0, 1.0),
            minHeight: 10,
          ),
        ),
        const SizedBox(height: 4),
        Text('$minutes / $minutesGoal ${t('daqiqa', 'мин')}',
            style: theme.textTheme.bodySmall),
        const SizedBox(height: 16),
        FilledButton.icon(
          onPressed: onOpenFunctions,
          icon: const Icon(Icons.add),
          label: Text(t('Mashq qo\'shish / GPS', 'Тренировка / GPS')),
        ),
        const SizedBox(height: 16),
        const WaterCard(),
        const SizedBox(height: 8),
        Card(
          child: ListTile(
            leading: const Icon(Icons.local_fire_department_outlined),
            title: Text('${app.streak} ${t('kunlik seriya', 'дн. подряд')}'),
            subtitle: Text(t('Qadam maqsadi ketma-ket bajarilgan kunlar',
                'Дни подряд с выполненной целью по шагам')),
          ),
        ),
        Card(
          color: theme.colorScheme.tertiaryContainer,
          child: ListTile(
            leading: Icon(Icons.lightbulb_outline,
                color: theme.colorScheme.onTertiaryContainer),
            title: Text(
              t('Kun maslahati', 'Совет дня'),
              style: TextStyle(color: theme.colorScheme.onTertiaryContainer),
            ),
            subtitle: Text(
              tipOfDay(now, t),
              style: TextStyle(color: theme.colorScheme.onTertiaryContainer),
            ),
          ),
        ),
      ],
    );
  }
}

class _LevelCard extends StatelessWidget {
  const _LevelCard({required this.level});

  final LevelInfo level;

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    return Card(
      color: scheme.primaryContainer,
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(
          children: [
            CircleAvatar(
              backgroundColor: scheme.primary,
              foregroundColor: scheme.onPrimary,
              child: Text('${level.level}',
                  style: const TextStyle(fontWeight: FontWeight.bold)),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    '${t('Daraja', 'Уровень')} ${level.level} • ${levelTitle(level.level, t)}',
                    style: theme.textTheme.titleSmall?.copyWith(
                      color: scheme.onPrimaryContainer,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  const SizedBox(height: 6),
                  ClipRRect(
                    borderRadius: BorderRadius.circular(6),
                    child: LinearProgressIndicator(
                      value: level.progress,
                      minHeight: 8,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    '${formatInt(level.xp)} / ${formatInt(level.nextLevelXp)} XP',
                    style: theme.textTheme.labelSmall
                        ?.copyWith(color: scheme.onPrimaryContainer),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _SensorBanner extends StatelessWidget {
  const _SensorBanner({required this.app});

  final AppState app;

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final scheme = Theme.of(context).colorScheme;

    String? text;
    var denied = false;
    switch (app.sensorStatus) {
      case SensorStatus.denied:
        denied = true;
        text = t(
          'Qadam sanash uchun "Jismoniy faollik" ruxsati kerak.',
          'Для подсчёта шагов нужно разрешение «Физическая активность».',
        );
      case SensorStatus.unavailable:
        text = t(
          'Bu qurilmada qadam datchigi mavjud emas. Qadamlarni qo\'lda kiriting.',
          'На этом устройстве нет датчика шагов. Вводите шаги вручную.',
        );
      case SensorStatus.starting:
      case SensorStatus.active:
        if (app.stepSource == StepSource.accelerometer) {
          text = t(
            'Qadamlar akselerometr orqali sanalmoqda (taxminiy).',
            'Шаги считаются по акселерометру (приблизительно).',
          );
        }
    }
    if (text == null) return const SizedBox.shrink();

    return Card(
      color: scheme.secondaryContainer,
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(text, style: TextStyle(color: scheme.onSecondaryContainer)),
            if (denied)
              Wrap(
                spacing: 8,
                children: [
                  TextButton(
                    onPressed: app.startStepCounter,
                    child: Text(t('Ruxsat berish', 'Разрешить')),
                  ),
                  TextButton(
                    onPressed: app.openSystemSettings,
                    child: Text(t('Sozlamalar', 'Настройки')),
                  ),
                  TextButton(
                    onPressed: app.useAccelerometer,
                    child: Text(t('Akselerometr', 'Акселерометр')),
                  ),
                ],
              ),
          ],
        ),
      ),
    );
  }
}
