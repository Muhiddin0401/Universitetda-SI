import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../models/reminder.dart';
import '../../providers/app_state.dart';
import '../../services/notification_service.dart';
import '../../utils/format.dart';

class RemindersTab extends StatelessWidget {
  const RemindersTab({super.key});

  Future<void> _toggle(BuildContext context, Reminder r, bool on) async {
    final app = context.read<AppState>();
    final t = context.tRead;
    final messenger = ScaffoldMessenger.of(context);
    if (on) {
      final ok = await NotificationService.instance.requestPermission();
      if (!ok) {
        messenger.showSnackBar(SnackBar(
          content: Text(t(
            'Bildirishnomalarga ruxsat berilmadi. Telefon sozlamalaridan yoqing.',
            'Уведомления не разрешены. Включите их в настройках телефона.',
          )),
        ));
        return;
      }
    }
    await app.setReminder(r.copyWith(enabled: on));
  }

  Future<void> _pickTime(BuildContext context, Reminder r) async {
    final app = context.read<AppState>();
    final picked = await showTimePicker(
      context: context,
      initialTime: TimeOfDay(hour: r.hour, minute: r.minute),
    );
    if (picked != null) {
      await app.setReminder(
        r.copyWith(hour: picked.hour, minute: picked.minute),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final app = context.watch<AppState>();

    String title(Reminder r) => r.id == Reminder.reminderWorkout
        ? t('Mashq eslatmasi', 'Напоминание о тренировке')
        : t('Qadam maqsadi eslatmasi', 'Напоминание о цели по шагам');
    String subtitle(Reminder r) => r.id == Reminder.reminderWorkout
        ? t('Har kuni mashq qilishni eslatadi', 'Ежедневно напоминает потренироваться')
        : t('Kunlik qadam maqsadini tekshirishni eslatadi',
            'Напоминает проверить дневную цель по шагам');

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        for (final r in app.reminders)
          Card(
            child: Padding(
              padding: const EdgeInsets.symmetric(vertical: 8),
              child: Column(
                children: [
                  SwitchListTile(
                    secondary: Icon(
                      r.id == Reminder.reminderWorkout
                          ? Icons.fitness_center
                          : Icons.directions_walk,
                    ),
                    title: Text(title(r)),
                    subtitle: Text(subtitle(r)),
                    value: r.enabled,
                    onChanged: (v) => _toggle(context, r, v),
                  ),
                  ListTile(
                    leading: const Icon(Icons.schedule),
                    title: Text(t('Vaqt', 'Время')),
                    trailing: Text(
                      formatHm(r.hour, r.minute),
                      style: theme.textTheme.titleMedium
                          ?.copyWith(fontWeight: FontWeight.bold),
                    ),
                    enabled: r.enabled,
                    onTap: r.enabled ? () => _pickTime(context, r) : null,
                  ),
                ],
              ),
            ),
          ),
        const SizedBox(height: 8),
        OutlinedButton.icon(
          onPressed: () async {
            final state = context.read<AppState>();
            final t = context.tRead;
            final messenger = ScaffoldMessenger.of(context);
            final ok = await NotificationService.instance.requestPermission();
            if (!ok) {
              messenger.showSnackBar(SnackBar(
                content: Text(t('Bildirishnomalarga ruxsat berilmadi.',
                    'Уведомления не разрешены.')),
              ));
              return;
            }
            await state.sendTestNotification();
          },
          icon: const Icon(Icons.notifications_outlined),
          label: Text(t('Sinov bildirishnomasi', 'Тестовое уведомление')),
        ),
        const SizedBox(height: 12),
        Text(
          t(
            'Eslatmalar internetsiz, faqat qurilmaning o\'zida ishlaydi.',
            'Напоминания работают без интернета, только на самом устройстве.',
          ),
          style: theme.textTheme.bodySmall,
        ),
      ],
    );
  }
}
