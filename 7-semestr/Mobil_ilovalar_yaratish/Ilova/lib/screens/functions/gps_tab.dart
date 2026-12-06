import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../l10n/t.dart';
import '../../models/activity_entry.dart';
import '../../models/activity_type.dart';
import '../../providers/app_state.dart';
import '../../services/gps_tracker.dart';
import '../../utils/format.dart';

class GpsTab extends StatelessWidget {
  const GpsTab({super.key});

  @override
  Widget build(BuildContext context) {
    final app = context.read<AppState>();

    return ListenableBuilder(
      listenable: app.gps,
      builder: (context, _) => _GpsBody(app: app, gps: app.gps),
    );
  }
}

class _GpsBody extends StatelessWidget {
  const _GpsBody({required this.app, required this.gps});

  final AppState app;
  final GpsTracker gps;

  Future<void> _start(BuildContext context, ActivityType type) async {
    await gps.start(type);
  }

  Future<void> _stop(BuildContext context) async {
    final t = context.tRead;
    final messenger = ScaffoldMessenger.of(context);
    final type = gps.type;
    final result = gps.stop();
    final rawMinutes = (result.duration.inSeconds / 60).round();
    final int minutes = result.duration.inSeconds < 30
        ? 0
        : (rawMinutes < 1 ? 1 : (rawMinutes > 1000 ? 1000 : rawMinutes));

    if (minutes == 0) {
      messenger.showSnackBar(SnackBar(
        content: Text(t('Juda qisqa — saqlanmadi', 'Слишком коротко — не сохранено')),
      ));
      return;
    }
    await app.addActivity(
      type: type,
      minutes: minutes,
      date: DateTime.now(),
      distanceKm: result.distanceKm,
      source: ActivitySource.gps,
      note: 'GPS',
    );
    messenger.showSnackBar(SnackBar(
      content: Text(
        '${t('Saqlandi', 'Сохранено')}: ${formatDouble(result.distanceKm, 2)} ${t('km', 'км')}, '
        '${formatDuration(result.duration)}',
      ),
    ));
  }

  String? _accessMessage(T t) {
    switch (gps.lastAccess) {
      case GpsAccess.serviceDisabled:
        return t('GPS (joylashuv) o\'chirilgan. Uni yoqing.',
            'GPS (геолокация) выключен. Включите его.');
      case GpsAccess.denied:
        return t('Joylashuv ruxsati berilmadi.',
            'Разрешение на геолокацию не выдано.');
      case GpsAccess.deniedForever:
        return t('Joylashuv ruxsati butunlay rad etilgan. Sozlamalardan yoqing.',
            'Доступ к геолокации запрещён навсегда. Включите в настройках.');
      case GpsAccess.granted:
      case null:
        return null;
    }
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final idle = gps.status == GpsStatus.idle;
    final running = gps.status == GpsStatus.running;
    final msg = idle ? _accessMessage(t) : null;

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        if (idle) ...[
          Text(t('Faoliyat turi', 'Вид активности'),
              style: theme.textTheme.titleSmall),
          const SizedBox(height: 8),
          Wrap(
            spacing: 8,
            children: [
              for (final type in ActivityType.values.where((e) => e.supportsGps))
                ChoiceChip(
                  avatar: Icon(type.icon, size: 18),
                  label: Text(type.label(t)),
                  selected: gps.type == type,
                  onSelected: (_) => gps.setType(type),
                ),
            ],
          ),
          const SizedBox(height: 16),
        ],
        Card(
          child: Padding(
            padding: const EdgeInsets.symmetric(vertical: 24, horizontal: 16),
            child: Column(
              children: [
                Icon(gps.type.icon, size: 40, color: theme.colorScheme.primary),
                const SizedBox(height: 8),
                Text(
                  formatDouble(gps.distanceKm, 2),
                  style: theme.textTheme.displayLarge
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
                Text(t('km', 'км'), style: theme.textTheme.titleMedium),
                const SizedBox(height: 16),
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceAround,
                  children: [
                    _Metric(
                      label: t('Vaqt', 'Время'),
                      value: formatDuration(gps.elapsed),
                    ),
                    _Metric(
                      label: t('Tezlik', 'Скорость'),
                      value:
                          '${formatDouble(gps.avgSpeedKmh, 1)} ${t('km/soat', 'км/ч')}',
                    ),
                    _Metric(
                      label: t('Temp', 'Темп'),
                      value: gps.paceMinPerKm == 0
                          ? '—'
                          : '${formatDouble(gps.paceMinPerKm, 1)} ${t('daq/km', 'мин/км')}',
                    ),
                  ],
                ),
                if (running && gps.fixCount == 0)
                  Padding(
                    padding: const EdgeInsets.only(top: 16),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        const SizedBox(
                          width: 16,
                          height: 16,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        ),
                        const SizedBox(width: 8),
                        Text(t('GPS signali qidirilmoqda...',
                            'Поиск сигнала GPS...')),
                      ],
                    ),
                  ),
              ],
            ),
          ),
        ),
        if (msg != null)
          Card(
            color: theme.colorScheme.errorContainer,
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(msg,
                      style:
                          TextStyle(color: theme.colorScheme.onErrorContainer)),
                  Wrap(
                    spacing: 8,
                    children: [
                      if (gps.lastAccess == GpsAccess.serviceDisabled)
                        TextButton(
                          onPressed: gps.openLocationSettings,
                          child: Text(t('GPS sozlamalari', 'Настройки GPS')),
                        ),
                      if (gps.lastAccess == GpsAccess.deniedForever)
                        TextButton(
                          onPressed: gps.openAppSettings,
                          child: Text(t('Ilova sozlamalari', 'Настройки приложения')),
                        ),
                    ],
                  ),
                ],
              ),
            ),
          ),
        const SizedBox(height: 16),
        if (idle)
          FilledButton.icon(
            onPressed: () => _start(context, gps.type),
            icon: const Icon(Icons.play_arrow),
            label: Text(t('Boshlash', 'Старт')),
          )
        else
          Row(
            children: [
              Expanded(
                child: OutlinedButton.icon(
                  onPressed: running ? gps.pause : gps.resume,
                  icon: Icon(running ? Icons.pause : Icons.play_arrow),
                  label: Text(running
                      ? t('Pauza', 'Пауза')
                      : t('Davom etish', 'Продолжить')),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: FilledButton.icon(
                  onPressed: () => _stop(context),
                  icon: const Icon(Icons.stop),
                  label: Text(t('Tugatish', 'Завершить')),
                ),
              ),
            ],
          ),
        const SizedBox(height: 16),
        Text(
          t(
            'Eslatma: GPS ilova ochiq va ekran yoqilgan holatda ishlaydi. '
                'Eng yaxshi natija uchun ochiq joyda foydalaning. Tugatganingizda natija mashq sifatida saqlanadi.',
            'Примечание: GPS работает, пока приложение открыто и экран включён. '
                'Лучше всего — на открытом воздухе. После завершения результат сохраняется как тренировка.',
          ),
          style: theme.textTheme.bodySmall,
        ),
      ],
    );
  }
}

class _Metric extends StatelessWidget {
  const _Metric({required this.label, required this.value});

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Column(
      children: [
        Text(value,
            style: theme.textTheme.titleMedium
                ?.copyWith(fontWeight: FontWeight.bold)),
        Text(label, style: theme.textTheme.bodySmall),
      ],
    );
  }
}
