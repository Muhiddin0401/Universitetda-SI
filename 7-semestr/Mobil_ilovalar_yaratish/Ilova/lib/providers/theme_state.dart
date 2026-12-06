import 'package:flutter/material.dart';

import '../db/settings_repository.dart';

class ThemeState extends ChangeNotifier {
  final SettingsRepository _settings = SettingsRepository();

  ThemeMode mode = ThemeMode.system;

  Future<void> init() async {
    final name = await _settings.get(SettingsRepository.keyTheme);
    mode = ThemeMode.values.firstWhere(
      (m) => m.name == name,
      orElse: () => ThemeMode.system,
    );
    notifyListeners();
  }

  Future<void> setMode(ThemeMode m) async {
    mode = m;
    notifyListeners();
    await _settings.set(SettingsRepository.keyTheme, m.name);
  }
}
