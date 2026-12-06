import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../models/activity_entry.dart';
import '../../models/activity_type.dart';
import '../../providers/app_state.dart';
import '../../utils/format.dart';

class JournalView extends StatelessWidget {
  const JournalView({super.key});

  Future<void> _confirmDelete(BuildContext context, ActivityEntry a) async {
    final app = context.read<AppState>();
    final t = context.tRead;
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(t('Mashqni o\'chirish?', 'Удалить тренировку?')),
        content: Text(a.type.label(t)),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(ctx, false),
            child: Text(t('Bekor qilish', 'Отмена')),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(ctx, true),
            child: Text(t('O\'chirish', 'Удалить')),
          ),
        ],
      ),
    );
    if (ok == true) await app.deleteActivity(a.id);
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final app = context.watch<AppState>();
    if (app.loading) return const Center(child: CircularProgressIndicator());

    final list = app.activities;
    if (list.isEmpty) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Icon(Icons.history, size: 56, color: theme.colorScheme.outline),
              const SizedBox(height: 8),
              Text(
                t('Hali mashqlar yo\'q. "Funksiyalar" bo\'limida birinchi mashqni qo\'shing.',
                    'Тренировок пока нет. Добавьте первую в разделе «Функции».'),
                textAlign: TextAlign.center,
              ),
            ],
          ),
        ),
      );
    }

    final children = <Widget>[];
    DateTime? current;
    for (final a in list) {
      final day = dateOnly(a.date);
      if (current == null || current != day) {
        current = day;
        children.add(Padding(
          padding: const EdgeInsets.fromLTRB(4, 12, 4, 4),
          child: Text(
            formatDateWithWeekday(day, t),
            style: theme.textTheme.titleSmall
                ?.copyWith(color: theme.colorScheme.primary),
          ),
        ));
      }
      children.add(Card(
        child: ListTile(
          leading: CircleAvatar(child: Icon(a.type.icon)),
          title: Text(a.type.label(t)),
          subtitle: Text(
            '${a.minutes} ${t('daqiqa', 'мин')} • ${formatTime(a.date)}'
            '${a.distanceKm > 0 ? ' • ${formatDouble(a.distanceKm, 2)} ${t('km', 'км')}' : ''}'
            '${a.source == ActivitySource.gps ? ' • GPS' : ''}'
            '${a.note.isNotEmpty && a.note != 'GPS' ? '\n${a.note}' : ''}',
          ),
          isThreeLine: a.note.isNotEmpty && a.note != 'GPS',
          trailing: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text('${a.calories.round()} ${t('kkal', 'ккал')}'),
              IconButton(
                tooltip: t('O\'chirish', 'Удалить'),
                icon: const Icon(Icons.delete_outline),
                onPressed: () => _confirmDelete(context, a),
              ),
            ],
          ),
        ),
      ));
    }

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 0, 16, 24),
      children: children,
    );
  }
}
