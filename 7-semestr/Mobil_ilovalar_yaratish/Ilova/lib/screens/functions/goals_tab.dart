import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../providers/app_state.dart';
import '../../utils/format.dart';

class GoalsTab extends StatefulWidget {
  const GoalsTab({super.key});

  @override
  State<GoalsTab> createState() => _GoalsTabState();
}

class _GoalsTabState extends State<GoalsTab> {
  late double _steps;
  late double _minutes;
  late double _calories;
  late double _distance;
  bool _loaded = false;

  void _load(AppState app) {
    final p = app.profile;
    _steps = p.stepGoal.toDouble().clamp(1000.0, 30000.0);
    _minutes = p.minutesGoal.toDouble().clamp(5.0, 240.0);
    _calories = p.calorieGoal.toDouble().clamp(50.0, 2000.0);
    _distance = p.distanceGoalKm.clamp(1.0, 30.0);
    _loaded = true;
  }

  Future<void> _save() async {
    final app = context.read<AppState>();
    final t = context.tRead;
    final messenger = ScaffoldMessenger.of(context);
    await app.updateGoals(
      stepGoal: _steps.round(),
      minutesGoal: _minutes.round(),
      calorieGoal: _calories.round(),
      distanceGoalKm: double.parse(_distance.toStringAsFixed(1)),
    );
    messenger.showSnackBar(
      SnackBar(content: Text(t('Maqsadlar saqlandi', 'Цели сохранены'))),
    );
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final app = context.watch<AppState>();
    final theme = Theme.of(context);
    if (app.loading) return const Center(child: CircularProgressIndicator());
    if (!_loaded) _load(app);

    final now = DateTime.now();
    final steps = app.stepsOn(now);

    Widget goalSlider({
      required IconData icon,
      required String title,
      required String valueText,
      required double value,
      required double min,
      required double max,
      required int divisions,
      required ValueChanged<double> onChanged,
    }) {
      return Card(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 4),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Icon(icon, color: theme.colorScheme.primary),
                  const SizedBox(width: 8),
                  Expanded(child: Text(title, style: theme.textTheme.titleSmall)),
                  Text(valueText,
                      style: theme.textTheme.titleMedium
                          ?.copyWith(fontWeight: FontWeight.bold)),
                ],
              ),
              Slider(
                value: value,
                min: min,
                max: max,
                divisions: divisions,
                onChanged: onChanged,
              ),
            ],
          ),
        ),
      );
    }

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text(
          t('Kunlik maqsadlaringizni belgilang', 'Установите дневные цели'),
          style: theme.textTheme.titleMedium,
        ),
        const SizedBox(height: 4),
        Text(
          '${t('Bugun', 'Сегодня')}: ${formatInt(steps)} ${t('qadam', 'шагов')} • '
          '${formatDouble(app.distanceKmOn(now), 2)} ${t('km', 'км')} • '
          '${formatInt(app.caloriesOn(now).round())} ${t('kkal', 'ккал')} • '
          '${app.minutesOn(now)} ${t('daqiqa', 'мин')}',
          style: theme.textTheme.bodySmall,
        ),
        const SizedBox(height: 12),
        goalSlider(
          icon: Icons.directions_walk,
          title: t('Qadamlar', 'Шаги'),
          valueText: formatInt(_steps.round()),
          value: _steps,
          min: 1000,
          max: 30000,
          divisions: 58,
          onChanged: (v) => setState(() => _steps = v),
        ),
        goalSlider(
          icon: Icons.timer_outlined,
          title: t('Faol vaqt (daqiqa)', 'Активное время (мин)'),
          valueText: '${_minutes.round()}',
          value: _minutes,
          min: 5,
          max: 240,
          divisions: 47,
          onChanged: (v) => setState(() => _minutes = v),
        ),
        goalSlider(
          icon: Icons.local_fire_department,
          title: t('Kaloriya (kkal)', 'Калории (ккал)'),
          valueText: formatInt(_calories.round()),
          value: _calories,
          min: 50,
          max: 2000,
          divisions: 39,
          onChanged: (v) => setState(() => _calories = v),
        ),
        goalSlider(
          icon: Icons.route,
          title: t('Masofa (km)', 'Расстояние (км)'),
          valueText: formatDouble(_distance, 1),
          value: _distance,
          min: 1,
          max: 30,
          divisions: 58,
          onChanged: (v) => setState(() => _distance = v),
        ),
        const SizedBox(height: 8),
        FilledButton.icon(
          onPressed: _save,
          icon: const Icon(Icons.check),
          label: Text(t('Saqlash', 'Сохранить')),
        ),
        const SizedBox(height: 8),
        Text(
          t('Tavsiya: kattalar uchun kuniga taxminan 7 000–10 000 qadam.',
              'Рекомендация: взрослым — примерно 7 000–10 000 шагов в день.'),
          style: theme.textTheme.bodySmall,
        ),
      ],
    );
  }
}
