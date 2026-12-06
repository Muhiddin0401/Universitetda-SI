import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../providers/app_state.dart';
import '../utils/format.dart';

class WaterCard extends StatelessWidget {
  const WaterCard({super.key});

  @override
  Widget build(BuildContext context) {
    final app = context.watch<AppState>();
    final theme = Theme.of(context);
    final glasses = app.waterOn(DateTime.now());
    const goal = AppState.waterGoalGlasses;
    final shown = math.max(goal, glasses);
    final blue = Colors.lightBlue.shade400;

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Icon(Icons.water_drop, color: blue),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(context.t('Suv ichish', 'Питьё воды'), style: theme.textTheme.titleMedium),
                ),
                Text(
                  '${formatInt(glasses * AppState.glassMl)} ${context.t('ml', 'мл')}',
                  style: theme.textTheme.titleMedium?.copyWith(color: blue),
                ),
              ],
            ),
            const SizedBox(height: 12),
            Wrap(
              spacing: 4,
              runSpacing: 4,
              children: [
                for (var i = 0; i < shown; i++)
                  Icon(
                    i < glasses ? Icons.water_drop : Icons.water_drop_outlined,
                    size: 26,
                    color: i < glasses ? blue : theme.colorScheme.outline,
                  ),
              ],
            ),
            const SizedBox(height: 8),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                IconButton.filledTonal(
                  tooltip: context.t('Kamaytirish', 'Уменьшить'),
                  onPressed: glasses > 0 ? () => app.addWater(-1) : null,
                  icon: const Icon(Icons.remove),
                ),
                Text(
                  '$glasses / $goal ${context.t('stakan', 'стак.')}',
                  style: theme.textTheme.titleMedium,
                ),
                IconButton.filled(
                  tooltip: context.t('Stakan qo\'shish', 'Добавить стакан'),
                  onPressed: () => app.addWater(1),
                  icon: const Icon(Icons.add),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
