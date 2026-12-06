import 'package:sqflite/sqflite.dart';

import '../models/activity_entry.dart';
import '../models/reminder.dart';
import '../models/user_profile.dart';
import 'app_database.dart';

class DayRecord {
  const DayRecord({
    required this.day,
    required this.sensorSteps,
    required this.manualSteps,
    required this.water,
  });

  final String day;
  final int sensorSteps;
  final int manualSteps;
  final int water;
}

class UserRepository {
  UserRepository(this.uid);

  final String uid;

  Future<Database> get _db => AppDatabase.instance.db;

  Future<UserProfile?> loadProfile() async {
    final db = await _db;
    final rows = await db.query(
      'profiles',
      where: 'user_id = ?',
      whereArgs: [uid],
      limit: 1,
    );
    if (rows.isEmpty) return null;
    return UserProfile.fromMap(rows.first);
  }

  Future<void> saveProfile(UserProfile profile) async {
    final db = await _db;
    await db.insert(
      'profiles',
      profile.toMap(uid),
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  Future<List<ActivityEntry>> loadActivities() async {
    final db = await _db;
    final rows = await db.query(
      'activities',
      where: 'user_id = ?',
      whereArgs: [uid],
      orderBy: 'date DESC',
    );
    return rows.map(ActivityEntry.fromMap).toList();
  }

  Future<void> insertActivity(ActivityEntry entry) async {
    final db = await _db;
    await db.insert(
      'activities',
      entry.toMap(uid),
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  Future<void> deleteActivity(String id) async {
    final db = await _db;
    await db.delete(
      'activities',
      where: 'id = ? AND user_id = ?',
      whereArgs: [id, uid],
    );
  }

  Future<List<DayRecord>> loadDailyStats() async {
    final db = await _db;
    final rows = await db.query(
      'daily_stats',
      where: 'user_id = ?',
      whereArgs: [uid],
    );
    return rows
        .map(
          (r) => DayRecord(
            day: r['day'] as String,
            sensorSteps: (r['sensor_steps'] as num).toInt(),
            manualSteps: (r['manual_steps'] as num).toInt(),
            water: (r['water'] as num).toInt(),
          ),
        )
        .toList();
  }

  Future<void> saveDay(DayRecord r) async {
    final db = await _db;
    await db.insert(
      'daily_stats',
      {
        'user_id': uid,
        'day': r.day,
        'sensor_steps': r.sensorSteps,
        'manual_steps': r.manualSteps,
        'water': r.water,
      },
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  Future<Map<String, Object?>> loadStepState() async {
    final db = await _db;
    final rows = await db.query(
      'step_state',
      where: 'user_id = ?',
      whereArgs: [uid],
      limit: 1,
    );
    return rows.isEmpty ? <String, Object?>{} : rows.first;
  }

  Future<void> saveStepState({
    required String? baseDay,
    required int baseline,
    required int carry,
    required int lastSensor,
  }) async {
    final db = await _db;
    await db.insert(
      'step_state',
      {
        'user_id': uid,
        'base_day': baseDay,
        'baseline': baseline,
        'carry': carry,
        'last_sensor': lastSensor,
      },
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  Future<List<Reminder>> loadReminders() async {
    final db = await _db;
    final rows = await db.query(
      'reminders',
      where: 'user_id = ?',
      whereArgs: [uid],
    );
    return rows.map(Reminder.fromMap).toList();
  }

  Future<void> saveReminder(Reminder r) async {
    final db = await _db;
    await db.insert(
      'reminders',
      r.toMap(uid),
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }
}
