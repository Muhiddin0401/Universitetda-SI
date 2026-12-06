import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../models/activity_type.dart';
import '../../providers/app_state.dart';
import '../../utils/calc.dart';
import '../../utils/format.dart';

class WorkoutTab extends StatefulWidget {
  const WorkoutTab({super.key});

  @override
  State<WorkoutTab> createState() => _WorkoutTabState();
}

class _WorkoutTabState extends State<WorkoutTab> {
  final _formKey = GlobalKey<FormState>();
  final _minutes = TextEditingController(text: '30');
  final _distance = TextEditingController();
  final _note = TextEditingController();
  ActivityType _type = ActivityType.running;
  DateTime _date = DateTime.now();

  @override
  void dispose() {
    _minutes.dispose();
    _distance.dispose();
    _note.dispose();
    super.dispose();
  }

  Future<void> _pickDate() async {
    final now = DateTime.now();
    final d = await showDatePicker(
      context: context,
      initialDate: _date,
      firstDate: DateTime(now.year - 2),
      lastDate: now,
    );
    if (d != null) {
      setState(() => _date = DateTime(
            d.year,
            d.month,
            d.day,
            _date.hour,
            _date.minute,
          ));
    }
  }

  Future<void> _save() async {
    if (!_formKey.currentState!.validate()) return;
    final app = context.read<AppState>();
    final t = context.tRead;
    final messenger = ScaffoldMessenger.of(context);
    final minutes = int.parse(_minutes.text.trim());
    final distance =
        double.tryParse(_distance.text.trim().replaceAll(',', '.')) ?? 0;

    final now = DateTime.now();
    final when = isSameDay(_date, now)
        ? now
        : DateTime(_date.year, _date.month, _date.day, 12);

    await app.addActivity(
      type: _type,
      minutes: minutes,
      date: when,
      note: _note.text,
      distanceKm: distance,
    );
    if (!mounted) return;
    _distance.clear();
    _note.clear();
    FocusScope.of(context).unfocus();
    messenger.showSnackBar(
      SnackBar(content: Text(t('Mashq saqlandi', 'Тренировка сохранена'))),
    );
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final app = context.watch<AppState>();
    final todays = app.activitiesOn(DateTime.now());

    final minutes = int.tryParse(_minutes.text.trim()) ?? 0;
    final kcal = Calc.activityCalories(_type.met, app.profile.weightKg, minutes);

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(t('Mashq turi', 'Тип тренировки'),
                  style: theme.textTheme.titleSmall),
              const SizedBox(height: 8),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  for (final type in ActivityType.values)
                    ChoiceChip(
                      avatar: Icon(type.icon, size: 18),
                      label: Text(type.label(t)),
                      selected: _type == type,
                      onSelected: (_) => setState(() => _type = type),
                    ),
                ],
              ),
              const SizedBox(height: 16),
              TextFormField(
                controller: _minutes,
                keyboardType: TextInputType.number,
                onChanged: (_) => setState(() {}),
                decoration: InputDecoration(
                  labelText: t('Davomiyligi (daqiqa)', 'Длительность (мин)'),
                  prefixIcon: const Icon(Icons.timer_outlined),
                  border: const OutlineInputBorder(),
                ),
                validator: (v) {
                  final n = int.tryParse((v ?? '').trim());
                  if (n == null || n <= 0 || n > 600) {
                    return t('1 dan 600 gacha son kiriting',
                        'Введите число от 1 до 600');
                  }
                  return null;
                },
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _distance,
                keyboardType:
                    const TextInputType.numberWithOptions(decimal: true),
                decoration: InputDecoration(
                  labelText: t('Masofa (km, ixtiyoriy)', 'Расстояние (км, необязательно)'),
                  prefixIcon: const Icon(Icons.route),
                  border: const OutlineInputBorder(),
                ),
                validator: (v) {
                  final s = (v ?? '').trim();
                  if (s.isEmpty) return null;
                  final n = double.tryParse(s.replaceAll(',', '.'));
                  if (n == null || n < 0 || n > 500) {
                    return t('Noto\'g\'ri qiymat', 'Неверное значение');
                  }
                  return null;
                },
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _note,
                decoration: InputDecoration(
                  labelText: t('Izoh (ixtiyoriy)', 'Заметка (необязательно)'),
                  prefixIcon: const Icon(Icons.notes),
                  border: const OutlineInputBorder(),
                ),
              ),
              const SizedBox(height: 12),
              OutlinedButton.icon(
                onPressed: _pickDate,
                icon: const Icon(Icons.event),
                label: Text(formatDate(_date, t)),
              ),
              const SizedBox(height: 12),
              Card(
                color: theme.colorScheme.secondaryContainer,
                child: ListTile(
                  leading: const Icon(Icons.local_fire_department),
                  title: Text(
                    '≈ ${formatInt(kcal.round())} ${t('kkal', 'ккал')}',
                  ),
                  subtitle: Text(t('Taxminiy sarflangan kaloriya',
                      'Примерный расход калорий')),
                ),
              ),
              const SizedBox(height: 8),
              FilledButton.icon(
                onPressed: _save,
                icon: const Icon(Icons.check),
                label: Text(t('Saqlash', 'Сохранить')),
              ),
            ],
          ),
        ),
        const SizedBox(height: 24),
        Text(t('Bugungi mashqlar', 'Тренировки сегодня'),
            style: theme.textTheme.titleMedium),
        const SizedBox(height: 8),
        if (todays.isEmpty)
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Text(t('Bugun hali mashq yo\'q.', 'Сегодня тренировок пока нет.')),
            ),
          )
        else
          for (final a in todays)
            Card(
              child: ListTile(
                leading: CircleAvatar(child: Icon(a.type.icon)),
                title: Text(a.type.label(t)),
                subtitle: Text(
                  '${a.minutes} ${t('daqiqa', 'мин')} • ${formatTime(a.date)}'
                  '${a.distanceKm > 0 ? ' • ${formatDouble(a.distanceKm, 2)} ${t('km', 'км')}' : ''}',
                ),
                trailing: Text('${a.calories.round()} ${t('kkal', 'ккал')}'),
              ),
            ),
      ],
    );
  }
}
