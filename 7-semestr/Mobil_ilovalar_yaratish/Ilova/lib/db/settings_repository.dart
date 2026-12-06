import 'package:sqflite/sqflite.dart';

import 'app_database.dart';

class SettingsRepository {
  static const String keyLang = 'lang';
  static const String keyTheme = 'theme_mode';
  static const String keyCurrentUser = 'current_user';

  Future<String?> get(String key) async {
    final db = await AppDatabase.instance.db;
    final rows = await db.query(
      'settings',
      columns: ['setting_value'],
      where: 'setting_key = ?',
      whereArgs: [key],
      limit: 1,
    );
    if (rows.isEmpty) return null;
    return rows.first['setting_value'] as String?;
  }

  Future<void> set(String key, String? value) async {
    final db = await AppDatabase.instance.db;
    if (value == null) {
      await db.delete('settings', where: 'setting_key = ?', whereArgs: [key]);
      return;
    }
    await db.insert(
      'settings',
      {'setting_key': key, 'setting_value': value},
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }
}
