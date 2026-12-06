import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../providers/app_state.dart';
import '../../services/step_service.dart';
import '../../utils/calc.dart';
import '../../utils/format.dart';
import '../../widgets/manual_steps_dialog.dart';
import '../../widgets/stat_tile.dart';

class StepsTab extends StatelessWidget {
  const StepsTab({super.key});

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final app = context.watch<AppState>();
    final now = DateTime.now();
    final steps = app.stepsOn(now);

    final sourceText = switch (app.stepSource) {
      StepSource.pedometer =>
        t('Qurilmaning qadam datchigi', 'Датчик шагов устройства'),
      StepSource.accelerometer => t('Akselerometr', 'Акселерометр'),
      StepSource.none => t('Tanlanmagan', 'Не выбран'),
    };
    final statusText = switch (app.sensorStatus) {
      SensorStatus.starting => t('Ishga tushmoqda...', 'Запуск...'),
      SensorStatus.active => t('Faol', 'Активен'),
      SensorStatus.denied => t('Ruxsat berilmagan', 'Нет разрешения'),
      SensorStatus.unavailable => t('Mavjud emas', 'Недоступен'),
    };

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                Text(t('Bugungi qadamlar', 'Шаги сегодня'),
                    style: theme.textTheme.titleMedium),
                const SizedBox(height: 4),
                Text(
                  formatInt(steps),
                  style: theme.textTheme.displayMedium
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
                Text(
                  '${t('Maqsad', 'Цель')}: ${formatInt(app.profile.stepGoal)}',
                  style: theme.textTheme.bodyMedium,
                ),
              ],
            ),
          ),
        ),
        const SizedBox(height: 8),
        Row(
          children: [
            Expanded(
              child: StatTile(
                icon: Icons.route,
                label: t('Masofa', 'Расстояние'),
                value: formatDouble(
                    Calc.distanceKm(steps, app.profile.heightCm), 2),
                unit: t('km', 'км'),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: StatTile(
                icon: Icons.local_fire_department,
                label: t('Kaloriya', 'Калории'),
                value: formatInt(
                    Calc.stepCalories(steps, app.profile.weightKg).round()),
                unit: t('kkal', 'ккал'),
                color: Colors.deepOrange,
              ),
            ),
          ],
        ),
        const SizedBox(height: 8),
        Card(
          child: Column(
            children: [
              ListTile(
                leading: const Icon(Icons.sensors),
                title: Text(t('Manba', 'Источник')),
                subtitle: Text(sourceText),
                trailing: Text(statusText),
              ),
              if (app.sensorStatus == SensorStatus.denied)
                Padding(
                  padding: const EdgeInsets.fromLTRB(16, 0, 16, 8),
                  child: Wrap(
                    spacing: 8,
                    children: [
                      FilledButton.tonal(
                        onPressed: app.startStepCounter,
                        child: Text(t('Ruxsat berish', 'Разрешить')),
                      ),
                      OutlinedButton(
                        onPressed: app.openSystemSettings,
                        child: Text(t('Sozlamalar', 'Настройки')),
                      ),
                    ],
                  ),
                ),
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 0, 16, 12),
                child: SegmentedButton<StepSource>(
                  segments: [
                    ButtonSegment(
                      value: StepSource.pedometer,
                      icon: const Icon(Icons.directions_walk),
                      label: Text(t('Datchik', 'Датчик')),
                    ),
                    ButtonSegment(
                      value: StepSource.accelerometer,
                      icon: const Icon(Icons.vibration),
                      label: Text(t('Akselerometr', 'Акселер.')),
                    ),
                  ],
                  selected: {
                    app.stepSource == StepSource.accelerometer
                        ? StepSource.accelerometer
                        : StepSource.pedometer,
                  },
                  onSelectionChanged: (s) {
                    if (s.first == StepSource.accelerometer) {
                      app.useAccelerometer();
                    } else {
                      app.usePedometer();
                    }
                  },
                ),
              ),
            ],
          ),
        ),
        const SizedBox(height: 8),
        Text(
          t(
            'Datchik — telefonning o\'rnatilgan qadam sanagichi (aniqroq va kam quvvat sarflaydi). '
                'Agar datchik bo\'lmasa, akselerometr signali bo\'yicha taxminiy sanaladi.',
            'Датчик — встроенный счётчик шагов телефона (точнее и экономит батарею). '
                'Если датчика нет, шаги считаются приблизительно по сигналу акселерометра.',
          ),
          style: theme.textTheme.bodySmall,
        ),
        const SizedBox(height: 16),
        FilledButton.tonalIcon(
          onPressed: () async {
            final state = context.read<AppState>();
            final v = await ManualStepsDialog.show(context);
            if (v != null) await state.addManualSteps(v);
          },
          icon: const Icon(Icons.edit_outlined),
          label: Text(t('Qadamni qo\'lda kiritish', 'Ввести шаги вручную')),
        ),
      ],
    );
  }
}
