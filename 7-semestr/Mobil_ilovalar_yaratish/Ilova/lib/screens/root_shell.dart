import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../l10n/context_ext.dart';
import '../providers/app_state.dart';
import '../providers/auth_state.dart';
import '../providers/theme_state.dart';
import '../widgets/language_button.dart';
import 'functions_screen.dart';
import 'history_screen.dart';
import 'home_screen.dart';
import 'settings_screen.dart';

class RootShell extends StatefulWidget {
  const RootShell({super.key});

  @override
  State<RootShell> createState() => _RootShellState();
}

class _RootShellState extends State<RootShell> {
  int _index = 0;

  void _go(int i) => setState(() => _index = i);

  void _openSettings() {
    Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => const SettingsScreen()),
    );
  }

  @override
  Widget build(BuildContext context) {
    final t = context.t;
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final app = context.watch<AppState>();
    final auth = context.watch<AuthState>();

    final titles = [
      t('Bosh sahifa', 'Главная'),
      t('Asosiy funksiyalar', 'Основные функции'),
      t('Tarix va statistika', 'История и статистика'),
    ];

    return Scaffold(
      appBar: AppBar(
        title: Text(titles[_index]),
        actions: [
          const LanguageButton(),
          IconButton(
            tooltip: isDark
                ? t('Kunduzgi rejim', 'Дневной режим')
                : t('Tungi rejim', 'Ночной режим'),
            icon: Icon(isDark ? Icons.light_mode : Icons.dark_mode),
            onPressed: () => context
                .read<ThemeState>()
                .setMode(isDark ? ThemeMode.light : ThemeMode.dark),
          ),
        ],
      ),
      drawer: Drawer(
        child: SafeArea(
          child: Column(
            children: [
              UserAccountsDrawerHeader(
                decoration: BoxDecoration(color: theme.colorScheme.primary),
                currentAccountPicture: CircleAvatar(
                  backgroundColor: theme.colorScheme.onPrimary,
                  child: Icon(Icons.person,
                      size: 36, color: theme.colorScheme.primary),
                ),
                accountName: Text(
                  app.profile.name.isEmpty
                      ? (auth.current?.name ?? '')
                      : app.profile.name,
                ),
                accountEmail: Text('@${auth.current?.login ?? ''}'),
              ),
              ListTile(
                leading: const Icon(Icons.home_outlined),
                title: Text(titles[0]),
                selected: _index == 0,
                onTap: () {
                  Navigator.pop(context);
                  _go(0);
                },
              ),
              ListTile(
                leading: const Icon(Icons.apps),
                title: Text(titles[1]),
                selected: _index == 1,
                onTap: () {
                  Navigator.pop(context);
                  _go(1);
                },
              ),
              ListTile(
                leading: const Icon(Icons.bar_chart),
                title: Text(titles[2]),
                selected: _index == 2,
                onTap: () {
                  Navigator.pop(context);
                  _go(2);
                },
              ),
              const Divider(),
              ListTile(
                leading: const Icon(Icons.settings_outlined),
                title: Text(t('Sozlamalar', 'Настройки')),
                onTap: () {
                  Navigator.pop(context);
                  _openSettings();
                },
              ),
              const Spacer(),
              const Divider(),
              ListTile(
                leading: const Icon(Icons.logout),
                title: Text(t('Chiqish', 'Выйти')),
                onTap: () {
                  Navigator.pop(context);
                  context.read<AuthState>().signOut();
                },
              ),
            ],
          ),
        ),
      ),
      body: IndexedStack(
        index: _index,
        children: [
          HomeScreen(onOpenFunctions: () => _go(1)),
          const FunctionsScreen(),
          const HistoryScreen(),
        ],
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _index,
        onDestinationSelected: _go,
        destinations: [
          NavigationDestination(
            icon: const Icon(Icons.home_outlined),
            selectedIcon: const Icon(Icons.home),
            label: t('Bosh sahifa', 'Главная'),
          ),
          NavigationDestination(
            icon: const Icon(Icons.apps_outlined),
            selectedIcon: const Icon(Icons.apps),
            label: t('Funksiyalar', 'Функции'),
          ),
          NavigationDestination(
            icon: const Icon(Icons.bar_chart_outlined),
            selectedIcon: const Icon(Icons.bar_chart),
            label: t('Tarix', 'История'),
          ),
        ],
      ),
    );
  }
}
