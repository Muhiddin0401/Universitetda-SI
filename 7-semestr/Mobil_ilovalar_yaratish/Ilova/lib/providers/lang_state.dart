import 'package:flutter/foundation.dart';

import '../db/settings_repository.dart';
import '../l10n/t.dart';

class LangState extends ChangeNotifier {
  final SettingsRepository _settings = SettingsRepository();

  AppLang lang = AppLang.ru;

  T get t => T(lang);

  Future<void> init() async {
    final v = await _settings.get(SettingsRepository.keyLang);
    lang = AppLang.values.firstWhere(
      (l) => l.name == v,
      orElse: () => AppLang.ru,
    );
    notifyListeners();
  }

  Future<void> setLang(AppLang l) async {
    if (l == lang) return;
    lang = l;
    notifyListeners();
    await _settings.set(SettingsRepository.keyLang, l.name);
  }
}
