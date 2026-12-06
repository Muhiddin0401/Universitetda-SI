import 'package:flutter/material.dart';

import '../l10n/context_ext.dart';
import 'history/achievements_view.dart';
import 'history/journal_view.dart';
import 'history/stats_view.dart';

class HistoryScreen extends StatelessWidget {
  const HistoryScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    return DefaultTabController(
      length: 3,
      child: Column(
        children: [
          TabBar(
            tabs: [
              Tab(
                icon: const Icon(Icons.show_chart),
                text: t('Statistika', 'Статистика'),
              ),
              Tab(
                icon: const Icon(Icons.history),
                text: t('Tarix', 'История'),
              ),
              Tab(
                icon: const Icon(Icons.emoji_events_outlined),
                text: t('Yutuqlar', 'Награды'),
              ),
            ],
          ),
          const Expanded(
            child: TabBarView(
              children: [
                StatsView(),
                JournalView(),
                AchievementsView(),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
