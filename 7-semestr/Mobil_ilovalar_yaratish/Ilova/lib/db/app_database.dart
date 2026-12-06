import 'package:path/path.dart' as p;
import 'package:sqflite/sqflite.dart';

class AppDatabase {
  AppDatabase._();

  static final AppDatabase instance = AppDatabase._();

  Future<Database>? _opening;

  Future<Database> get db => _opening ??= _open();

  Future<Database> _open() async {
    final dir = await getDatabasesPath();
    return openDatabase(
      p.join(dir, 'faollik_monitoring.db'),
      version: 1,
      onConfigure: (db) async {
        await db.execute('PRAGMA foreign_keys = ON');
      },
      onCreate: _onCreate,
    );
  }

  Future<void> _onCreate(Database db, int version) async {
    await db.execute('''
      CREATE TABLE accounts (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        login TEXT NOT NULL UNIQUE,
        salt TEXT NOT NULL,
        hash TEXT NOT NULL,
        created_at TEXT NOT NULL
      )
    ''');

    await db.execute('''
      CREATE TABLE settings (
        setting_key TEXT PRIMARY KEY,
        setting_value TEXT
      )
    ''');

    await db.execute('''
      CREATE TABLE profiles (
        user_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        weight_kg REAL NOT NULL,
        height_cm REAL NOT NULL,
        step_goal INTEGER NOT NULL,
        minutes_goal INTEGER NOT NULL,
        calorie_goal INTEGER NOT NULL,
        distance_goal_km REAL NOT NULL,
        completed INTEGER NOT NULL DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES accounts(id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE activities (
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        type TEXT NOT NULL,
        minutes INTEGER NOT NULL,
        calories REAL NOT NULL,
        distance_km REAL NOT NULL DEFAULT 0,
        date TEXT NOT NULL,
        note TEXT NOT NULL DEFAULT '',
        source TEXT NOT NULL DEFAULT 'manual',
        FOREIGN KEY (user_id) REFERENCES accounts(id) ON DELETE CASCADE
      )
    ''');
    await db.execute(
      'CREATE INDEX idx_activities_user_date ON activities(user_id, date)',
    );

    await db.execute('''
      CREATE TABLE daily_stats (
        user_id TEXT NOT NULL,
        day TEXT NOT NULL,
        sensor_steps INTEGER NOT NULL DEFAULT 0,
        manual_steps INTEGER NOT NULL DEFAULT 0,
        water INTEGER NOT NULL DEFAULT 0,
        PRIMARY KEY (user_id, day),
        FOREIGN KEY (user_id) REFERENCES accounts(id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE step_state (
        user_id TEXT PRIMARY KEY,
        base_day TEXT,
        baseline INTEGER NOT NULL DEFAULT 0,
        carry INTEGER NOT NULL DEFAULT 0,
        last_sensor INTEGER NOT NULL DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES accounts(id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE reminders (
        user_id TEXT NOT NULL,
        reminder_id TEXT NOT NULL,
        enabled INTEGER NOT NULL DEFAULT 0,
        hour INTEGER NOT NULL,
        minute INTEGER NOT NULL,
        PRIMARY KEY (user_id, reminder_id),
        FOREIGN KEY (user_id) REFERENCES accounts(id) ON DELETE CASCADE
      )
    ''');
  }
}
