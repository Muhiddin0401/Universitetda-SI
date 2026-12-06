import 'package:flutter/material.dart';

import '../l10n/context_ext.dart';
import 'functions/goals_tab.dart';
import 'functions/gps_tab.dart';
import 'functions/reminders_tab.dart';
import 'functions/steps_tab.dart';
import 'functions/workout_tab.dart';

class FunctionsScreen extends StatelessWidget {
  const FunctionsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    return DefaultTabController(
      length: 5,
      child: Column(
        children: [
          TabBar(
            isScrollable: true,
            tabAlignment: TabAlignment.start,
            tabs: [
              Tab(
                icon: const Icon(Icons.directions_walk),
                text: t('Qadamlar', 'Шаги'),
              ),
              Tab(
                icon: const Icon(Icons.fitness_center),
                text: t('Mashqlar', 'Тренировки'),
              ),
              Tab(
                icon: const Icon(Icons.gps_fixed),
                text: t('GPS masofa', 'GPS'),
              ),
              Tab(
                icon: const Icon(Icons.flag_outlined),
                text: t('Maqsadlar', 'Цели'),
              ),
              Tab(
                icon: const Icon(Icons.notifications_active_outlined),
                text: t('Eslatmalar', 'Напоминания'),
              ),
            ],
          ),
          const Expanded(
            child: TabBarView(
              children: [
                StepsTab(),
                WorkoutTab(),
                GpsTab(),
                GoalsTab(),
                RemindersTab(),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
