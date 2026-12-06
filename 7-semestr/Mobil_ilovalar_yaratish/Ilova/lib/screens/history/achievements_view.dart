import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../../l10n/context_ext.dart';
import '../../models/achievement.dart';
import '../../providers/app_state.dart';
import '../../utils/format.dart';

class AchievementsView extends StatelessWidget {
  const AchievementsView({super.key});

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    final app = context.watch<AppState>();
    if (app.loading) return const Center(child: CircularProgressIndicator());

    final stats = app.allTime;
    final list = buildAchievements(stats, app.profile, t);
    final level = levelFor(computeXp(stats, list));
    final unlocked = list.where((a) => a.unlocked).length;

    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Card(
          color: scheme.primaryContainer,
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  '${t('Daraja', 'Уровень')} ${level.level} • ${levelTitle(level.level, t)}',
                  style: theme.textTheme.titleMedium?.copyWith(
                    color: scheme.onPrimaryContainer,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 8),
                ClipRRect(
                  borderRadius: BorderRadius.circular(6),
                  child: LinearProgressIndicator(
                    value: level.progress,
                    minHeight: 10,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  '${formatInt(level.xp)} / ${formatInt(level.nextLevelXp)} XP • '
                  '$unlocked / ${list.length} ${t('yutuq', 'наград')}',
                  style: TextStyle(color: scheme.onPrimaryContainer),
                ),
              ],
            ),
          ),
        ),
        const SizedBox(height: 8),
        for (final a in list)
          Card(
            child: ListTile(
              leading: CircleAvatar(
                backgroundColor:
                    a.unlocked ? scheme.primary : scheme.surfaceContainerHighest,
                foregroundColor:
                    a.unlocked ? scheme.onPrimary : scheme.onSurfaceVariant,
                child: Icon(a.unlocked ? a.icon : Icons.lock_outline),
              ),
              title: Text(a.title),
              subtitle: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(a.description),
                  if (!a.unlocked) ...[
                    const SizedBox(height: 6),
                    LinearProgressIndicator(value: a.progress),
                    const SizedBox(height: 2),
                    Text(a.progressText, style: theme.textTheme.labelSmall),
                  ],
                ],
              ),
              trailing: a.unlocked
                  ? Icon(Icons.check_circle, color: scheme.primary)
                  : null,
              isThreeLine: !a.unlocked,
            ),
          ),
      ],
    );
  }
}
