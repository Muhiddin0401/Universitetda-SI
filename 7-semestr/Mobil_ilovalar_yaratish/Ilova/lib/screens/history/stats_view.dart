import 'dart:math' as math;

import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../l10n/t.dart';
import '../../models/activity_type.dart';
import '../../providers/app_state.dart';
import '../../utils/format.dart';

enum _Period { day, week, month }

enum _Metric { steps, distance, calories, minutes }

class StatsView extends StatefulWidget {
  const StatsView({super.key});

  @override
  State<StatsView> createState() => _StatsViewState();
}

class _StatsViewState extends State<StatsView> {
  _Period _period = _Period.week;
  _Metric _metric = _Metric.steps;
  DateTime _day = dateOnly(DateTime.now());

  double _value(DaySummary d, _Metric m) => switch (m) {
        _Metric.steps => d.steps.toDouble(),
        _Metric.distance => d.distanceKm,
        _Metric.calories => d.calories,
        _Metric.minutes => d.minutes.toDouble(),
      };

  String _title(_Metric m, T t) => switch (m) {
        _Metric.steps => t('Qadamlar', 'Шаги'),
        _Metric.distance => t('Masofa', 'Расстояние'),
        _Metric.calories => t('Kaloriya', 'Калории'),
        _Metric.minutes => t('Faol vaqt', 'Активность'),
      };

  String _unit(_Metric m, T t) => switch (m) {
        _Metric.steps => t('qadam', 'шагов'),
        _Metric.distance => t('km', 'км'),
        _Metric.calories => t('kkal', 'ккал'),
        _Metric.minutes => t('daqiqa', 'мин'),
      };

  String _fmt(_Metric m, double v) =>
      m == _Metric.distance ? formatDouble(v, 2) : formatInt(v.round());

  double _goal(_Metric m, AppState app) => switch (m) {
        _Metric.steps => app.profile.stepGoal.toDouble(),
        _Metric.distance => app.profile.distanceGoalKm,
        _Metric.calories => app.profile.calorieGoal.toDouble(),
        _Metric.minutes => app.profile.minutesGoal.toDouble(),
      };

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final app = context.watch<AppState>();
    if (app.loading) return const Center(child: CircularProgressIndicator());

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        SegmentedButton<_Period>(
          segments: [
            ButtonSegment(value: _Period.day, label: Text(t('Kun', 'День'))),
            ButtonSegment(value: _Period.week, label: Text(t('Hafta', 'Неделя'))),
            ButtonSegment(value: _Period.month, label: Text(t('Oy', 'Месяц'))),
          ],
          selected: {_period},
          onSelectionChanged: (s) => setState(() => _period = s.first),
        ),
        const SizedBox(height: 16),
        if (_period == _Period.day)
          ..._dayView(context, app, t)
        else
          ..._rangeView(context, app, t),
      ],
    );
  }

  List<Widget> _dayView(BuildContext context, AppState app, T t) {
    final theme = Theme.of(context);
    final today = dateOnly(DateTime.now());
    final s = app.summaryOn(_day);
    final byType = app.minutesByTypeOn(_day);

    Widget row(_Metric m) {
      final v = _value(s, m);
      final goal = _goal(m, app);
      final p = goal <= 0 ? 0.0 : math.min(1.0, v / goal);
      return Padding(
        padding: const EdgeInsets.symmetric(vertical: 8),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Expanded(child: Text(_title(m, t))),
                Text(
                  '${_fmt(m, v)} / ${_fmt(m, goal)} ${_unit(m, t)}',
                  style: theme.textTheme.bodyMedium
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
              ],
            ),
            const SizedBox(height: 6),
            ClipRRect(
              borderRadius: BorderRadius.circular(6),
              child: LinearProgressIndicator(value: p, minHeight: 8),
            ),
          ],
        ),
      );
    }

    return [
      Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          IconButton(
            tooltip: t('Oldingi kun', 'Предыдущий день'),
            icon: const Icon(Icons.chevron_left),
            onPressed: () =>
                setState(() => _day = daysBefore(_day, 1)),
          ),
          TextButton(
            onPressed: () async {
              final d = await showDatePicker(
                context: context,
                initialDate: _day,
                firstDate: DateTime(today.year - 2),
                lastDate: today,
              );
              if (d != null) setState(() => _day = dateOnly(d));
            },
            child: Text(
              formatDateWithWeekday(_day, t),
              style: theme.textTheme.titleMedium,
            ),
          ),
          IconButton(
            tooltip: t('Keyingi kun', 'Следующий день'),
            icon: const Icon(Icons.chevron_right),
            onPressed: _day.isBefore(today)
                ? () => setState(
                    () => _day = DateTime(_day.year, _day.month, _day.day + 1))
                : null,
          ),
        ],
      ),
      Card(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
          child: Column(
            children: [for (final m in _Metric.values) row(m)],
          ),
        ),
      ),
      const SizedBox(height: 8),
      Text(t('Shu kungi mashqlar', 'Тренировки за день'),
          style: theme.textTheme.titleMedium),
      const SizedBox(height: 8),
      if (byType.isEmpty)
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Text(t('Bu kunda mashq yo\'q.', 'В этот день тренировок нет.')),
          ),
        )
      else
        for (final e in byType.entries)
          Card(
            child: ListTile(
              leading: CircleAvatar(child: Icon(e.key.icon)),
              title: Text(e.key.label(t)),
              trailing: Text('${e.value} ${t('daqiqa', 'мин')}'),
            ),
          ),
    ];
  }

  List<Widget> _rangeView(BuildContext context, AppState app, T t) {
    final theme = Theme.of(context);
    final isWeek = _period == _Period.week;
    final n = isWeek ? 7 : 30;
    final days = app.lastDays(n);
    final values = days.map((d) => _value(d, _metric)).toList();

    final total = values.fold<double>(0, (a, b) => a + b);
    final avg = total / values.length;
    var bestIndex = 0;
    for (var i = 1; i < values.length; i++) {
      if (values[i] > values[bestIndex]) bestIndex = i;
    }
    final best = values[bestIndex];
    final goal = _goal(_metric, app);
    final maxY = math.max(math.max(best, goal), 1.0) * 1.2;
    final unit = _unit(_metric, t);

    return [
      SegmentedButton<_Metric>(
        showSelectedIcon: false,
        segments: [
          ButtonSegment(value: _Metric.steps, label: Text(t('Qadam', 'Шаги'))),
          ButtonSegment(value: _Metric.distance, label: Text(t('km', 'км'))),
          ButtonSegment(value: _Metric.calories, label: Text(t('kkal', 'ккал'))),
          ButtonSegment(value: _Metric.minutes, label: Text(t('daq', 'мин'))),
        ],
        selected: {_metric},
        onSelectionChanged: (s) => setState(() => _metric = s.first),
      ),
      const SizedBox(height: 16),
      Text(
        '${_title(_metric, t)} — ${isWeek ? t('oxirgi 7 kun', 'последние 7 дней') : t('oxirgi 30 kun', 'последние 30 дней')}',
        style: theme.textTheme.titleMedium,
      ),
      const SizedBox(height: 12),
      SizedBox(
        height: 260,
        child: BarChart(
          BarChartData(
            maxY: maxY,
            minY: 0,
            alignment: BarChartAlignment.spaceAround,
            gridData: const FlGridData(show: true, drawVerticalLine: false),
            borderData: FlBorderData(show: false),
            barTouchData: BarTouchData(
              touchTooltipData: BarTouchTooltipData(
                getTooltipItem: (group, groupIndex, rod, rodIndex) {
                  final d = days[group.x.toInt()].date;
                  return BarTooltipItem(
                    '${formatDate(d, t)}\n${_fmt(_metric, rod.toY)} $unit',
                    TextStyle(
                      color: theme.colorScheme.onInverseSurface,
                      fontWeight: FontWeight.bold,
                    ),
                  );
                },
              ),
            ),
            extraLinesData: goal > 0
                ? ExtraLinesData(horizontalLines: [
                    HorizontalLine(
                      y: goal,
                      color: theme.colorScheme.tertiary,
                      strokeWidth: 1.5,
                      dashArray: [6, 4],
                    ),
                  ])
                : null,
            titlesData: FlTitlesData(
              topTitles: const AxisTitles(
                sideTitles: SideTitles(showTitles: false),
              ),
              rightTitles: const AxisTitles(
                sideTitles: SideTitles(showTitles: false),
              ),
              leftTitles: const AxisTitles(
                sideTitles: SideTitles(showTitles: true, reservedSize: 44),
              ),
              bottomTitles: AxisTitles(
                sideTitles: SideTitles(
                  showTitles: true,
                  reservedSize: 32,
                  getTitlesWidget: (value, meta) {
                    final i = value.toInt();
                    if (i < 0 || i >= days.length) {
                      return const SizedBox.shrink();
                    }

                    if (!isWeek && (days.length - 1 - i) % 5 != 0) {
                      return const SizedBox.shrink();
                    }
                    final d = days[i].date;
                    return SideTitleWidget(
                      axisSide: meta.axisSide,
                      child: Text(
                        isWeek ? weekdayShort(d, t) : '${d.day}',
                        style: theme.textTheme.labelMedium,
                      ),
                    );
                  },
                ),
              ),
            ),
            barGroups: [
              for (var i = 0; i < values.length; i++)
                BarChartGroupData(
                  x: i,
                  barRods: [
                    BarChartRodData(
                      toY: values[i],
                      width: isWeek ? 18 : 6,
                      color: i == days.length - 1
                          ? theme.colorScheme.primary
                          : theme.colorScheme.primary.withValues(alpha: 0.55),
                      borderRadius: const BorderRadius.vertical(
                        top: Radius.circular(4),
                      ),
                    ),
                  ],
                ),
            ],
          ),
        ),
      ),
      if (goal > 0)
        Padding(
          padding: const EdgeInsets.only(top: 8),
          child: Text(
            '${t('Punktir chiziq — kunlik maqsad', 'Пунктир — дневная цель')} (${_fmt(_metric, goal)} $unit)',
            style: theme.textTheme.bodySmall,
          ),
        ),
      const SizedBox(height: 16),
      Row(
        children: [
          Expanded(
            child: _SummaryCard(
              title: t('O\'rtacha', 'В среднем'),
              value: _fmt(_metric, avg),
              unit: unit,
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: _SummaryCard(
              title: t('Jami', 'Всего'),
              value: _fmt(_metric, total),
              unit: unit,
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: _SummaryCard(
              title: t('Eng yaxshi', 'Лучший'),
              value: _fmt(_metric, best),
              unit: best > 0 ? formatDate(days[bestIndex].date, t) : unit,
            ),
          ),
        ],
      ),
      const SizedBox(height: 16),
      Card(
        child: ListTile(
          leading: const Icon(Icons.local_fire_department_outlined),
          title: Text('${app.streak} ${t('kunlik seriya', 'дн. подряд')}'),
          subtitle: Text(t('Qadam maqsadi ketma-ket bajarilgan kunlar',
              'Дни подряд с выполненной целью по шагам')),
        ),
      ),
    ];
  }
}

class _SummaryCard extends StatelessWidget {
  const _SummaryCard({
    required this.title,
    required this.value,
    required this.unit,
  });

  final String title;
  final String value;
  final String unit;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          children: [
            Text(title, style: theme.textTheme.labelMedium),
            const SizedBox(height: 4),
            FittedBox(
              fit: BoxFit.scaleDown,
              child: Text(
                value,
                style: theme.textTheme.titleLarge
                    ?.copyWith(fontWeight: FontWeight.bold),
              ),
            ),
            Text(
              unit,
              style: theme.textTheme.bodySmall,
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
            ),
          ],
        ),
      ),
    );
  }
}
