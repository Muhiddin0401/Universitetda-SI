import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/foundation.dart';
import 'package:permission_handler/permission_handler.dart';

import '../db/user_repository.dart';
import '../models/achievement.dart';
import '../models/activity_entry.dart';
import '../models/activity_type.dart';
import '../models/reminder.dart';
import '../models/user_profile.dart';
import '../services/gps_tracker.dart';
import '../services/notification_service.dart';
import '../services/step_service.dart';
import '../utils/calc.dart';
import '../utils/format.dart';
import 'lang_state.dart';

enum SensorStatus { starting, active, denied, unavailable }

class DaySummary {
  const DaySummary({
    required this.date,
    required this.steps,
    required this.minutes,
    required this.calories,
    required this.distanceKm,
  });

  final DateTime date;
  final int steps;
  final int minutes;
  final double calories;
  final double distanceKm;
}

class AppState extends ChangeNotifier {
  AppState({
    required this.uid,
    required this.lang,
    this.initialName = '',
  }) : _repo = UserRepository(uid);

  final String uid;
  final LangState lang;

  final String initialName;

  final UserRepository _repo;
  final StepService _stepService = StepService();

  final GpsTracker gps = GpsTracker();

  bool _disposed = false;

  bool loading = true;
  UserProfile profile = UserProfile.defaults();
  List<ActivityEntry> activities = [];
  List<Reminder> reminders = Reminder.defaults();

  SensorStatus sensorStatus = SensorStatus.starting;
  StepSource stepSource = StepSource.none;
  bool permanentlyDenied = false;

  static const int waterGoalGlasses = 8;
  static const int glassMl = 250;
  static const int _maxGlasses = 30;

  Map<String, int> _sensorByDay = {};
  Map<String, int> _manualByDay = {};
  Map<String, int> _waterByDay = {};
  final Set<String> _dirtyDays = {};

  String? _baseDay;
  int _baseline = 0;
  int _carry = 0;
  int _lastSensor = 0;

  Timer? _saveTimer;

  Future<void> init() async {
    profile = await _repo.loadProfile() ??
        UserProfile.defaults().copyWith(name: initialName);
    activities = await _repo.loadActivities();

    for (final r in await _repo.loadDailyStats()) {
      _sensorByDay[r.day] = r.sensorSteps;
      _manualByDay[r.day] = r.manualSteps;
      _waterByDay[r.day] = r.water;
    }

    final st = await _repo.loadStepState();
    _baseDay = st['base_day'] as String?;
    _baseline = (st['baseline'] as num?)?.toInt() ?? 0;
    _carry = (st['carry'] as num?)?.toInt() ?? 0;
    _lastSensor = (st['last_sensor'] as num?)?.toInt() ?? 0;

    final saved = await _repo.loadReminders();
    reminders = [
      for (final d in Reminder.defaults())
        saved.firstWhere((r) => r.id == d.id, orElse: () => d),
    ];

    if (_disposed) return;
    loading = false;
    notifyListeners();

    lang.addListener(_onLangChanged);
    await _rescheduleReminders();
    await startStepCounter();
  }

  @override
  void notifyListeners() {
    if (!_disposed) super.notifyListeners();
  }

  @override
  void dispose() {
    _disposed = true;
    lang.removeListener(_onLangChanged);
    if (_saveTimer != null) {
      _saveTimer!.cancel();
      _saveTimer = null;
      _flush();
    }
    _stepService.stopAll();
    gps.dispose();

    NotificationService.instance.cancelAll();
    super.dispose();
  }

  Future<void> startStepCounter() async {
    if (kIsWeb) {
      sensorStatus = SensorStatus.unavailable;
      notifyListeners();
      return;
    }
    final status = await _stepService.requestPermission();
    if (_disposed) return;
    if (!status.isGranted) {
      sensorStatus = SensorStatus.denied;
      permanentlyDenied = status.isPermanentlyDenied;
      notifyListeners();
      return;
    }
    permanentlyDenied = false;
    _usePedometer();
  }

  void _usePedometer() {
    _stepService.stopAccelerometer();
    stepSource = StepSource.pedometer;
    sensorStatus = SensorStatus.starting;
    notifyListeners();

    _stepService.startPedometer(
      onSteps: _onSensorSteps,

      onError: (_) => useAccelerometer(),
    );
  }

  void useAccelerometer() {
    if (_disposed) return;
    _stepService.stopPedometer();
    stepSource = StepSource.accelerometer;
    sensorStatus = SensorStatus.active;
    _stepService.startAccelerometer(onStep: _onAccelerometerStep);
    notifyListeners();
  }

  Future<void> usePedometer() async {
    if (sensorStatus == SensorStatus.denied) {
      await startStepCounter();
    } else {
      _usePedometer();
    }
  }

  Future<void> openSystemSettings() => openAppSettings();

  void _onSensorSteps(int sensorValue) {
    sensorStatus = SensorStatus.active;
    final today = dayKey(DateTime.now());

    if (_baseDay != today) {

      _baseDay = today;
      _baseline = sensorValue;
      _carry = 0;
    } else if (sensorValue < _lastSensor) {

      _carry = _sensorByDay[today] ?? 0;
      _baseline = 0;
    }
    _lastSensor = sensorValue;

    final steps = sensorValue - _baseline + _carry;
    _sensorByDay[today] = steps < 0 ? 0 : steps;
    _dirtyDays.add(today);

    _scheduleSave();
    notifyListeners();
  }

  void _onAccelerometerStep() {
    final today = dayKey(DateTime.now());
    _sensorByDay[today] = (_sensorByDay[today] ?? 0) + 1;
    _dirtyDays.add(today);
    _scheduleSave();
    notifyListeners();
  }

  void _scheduleSave() {
    _saveTimer ??= Timer(const Duration(seconds: 2), () {
      _saveTimer = null;
      _flush();
    });
  }

  DayRecord _recordFor(String day) => DayRecord(
        day: day,
        sensorSteps: _sensorByDay[day] ?? 0,
        manualSteps: _manualByDay[day] ?? 0,
        water: _waterByDay[day] ?? 0,
      );

  Future<void> _flush() async {
    final days = _dirtyDays.toList();
    _dirtyDays.clear();
    for (final d in days) {
      await _repo.saveDay(_recordFor(d));
    }
    await _repo.saveStepState(
      baseDay: _baseDay,
      baseline: _baseline,
      carry: _carry,
      lastSensor: _lastSensor,
    );
  }

  Future<void> addManualSteps(int steps) async {
    if (steps <= 0) return;
    final key = dayKey(DateTime.now());
    _manualByDay[key] = (_manualByDay[key] ?? 0) + steps;
    notifyListeners();
    await _repo.saveDay(_recordFor(key));
  }

  Future<void> addActivity({
    required ActivityType type,
    required int minutes,
    required DateTime date,
    String note = '',
    double distanceKm = 0,
    ActivitySource source = ActivitySource.manual,
  }) async {
    final entry = ActivityEntry(
      id: DateTime.now().microsecondsSinceEpoch.toString(),
      type: type,
      minutes: minutes,
      calories: Calc.activityCalories(type.met, profile.weightKg, minutes),
      distanceKm: distanceKm,
      date: date,
      note: note.trim(),
      source: source,
    );
    activities = [...activities, entry]
      ..sort((a, b) => b.date.compareTo(a.date));
    notifyListeners();
    await _repo.insertActivity(entry);
  }

  Future<void> deleteActivity(String id) async {
    activities = activities.where((a) => a.id != id).toList();
    notifyListeners();
    await _repo.deleteActivity(id);
  }

  Future<void> updateProfile(UserProfile p) async {
    profile = p;
    notifyListeners();
    await _repo.saveProfile(p);
  }

  Future<void> updateGoals({
    required int stepGoal,
    required int minutesGoal,
    required int calorieGoal,
    required double distanceGoalKm,
  }) {
    return updateProfile(
      profile.copyWith(
        stepGoal: stepGoal,
        minutesGoal: minutesGoal,
        calorieGoal: calorieGoal,
        distanceGoalKm: distanceGoalKm,
        completed: true,
      ),
    );
  }

  int waterOn(DateTime d) => _waterByDay[dayKey(d)] ?? 0;

  Future<void> addWater(int delta) async {
    final key = dayKey(DateTime.now());
    final next =
        math.min(_maxGlasses, math.max(0, (_waterByDay[key] ?? 0) + delta));
    _waterByDay[key] = next;
    notifyListeners();
    await _repo.saveDay(_recordFor(key));
  }

  Reminder reminder(String id) => reminders.firstWhere((r) => r.id == id);

  Future<void> setReminder(Reminder r) async {
    reminders = [for (final x in reminders) x.id == r.id ? r : x];
    notifyListeners();
    await _repo.saveReminder(r);
    await _applyReminder(r);
  }

  Future<void> _applyReminder(Reminder r) async {
    final service = NotificationService.instance;
    if (!r.enabled) {
      await service.cancel(r.notificationId);
      return;
    }
    final t = lang.t;
    final isWorkout = r.id == Reminder.reminderWorkout;
    await service.scheduleDaily(
      id: r.notificationId,
      hour: r.hour,
      minute: r.minute,
      title: isWorkout
          ? t('Faollik vaqti!', 'Время активности!')
          : t('Qadam maqsadi', 'Цель по шагам'),
      body: isWorkout
          ? t('Bugun mashq qilishni unutmang.',
              'Не забудьте сегодня потренироваться.')
          : t('Kunlik qadam maqsadingizni tekshiring.',
              'Проверьте, выполнили ли вы дневную цель по шагам.'),
    );
  }

  Future<void> _rescheduleReminders() async {
    for (final r in reminders) {
      await _applyReminder(r);
    }
  }

  void _onLangChanged() {

    _rescheduleReminders();
  }

  Future<void> sendTestNotification() {
    final t = lang.t;
    return NotificationService.instance.showNow(
      id: 1999,
      title: t('Faollik monitoringi', 'Мониторинг активности'),
      body: t('Eslatmalar ishlayapti!', 'Напоминания работают!'),
    );
  }

  Set<DateTime> _allDays() {
    final days = <DateTime>{};
    for (final k in [..._sensorByDay.keys, ..._manualByDay.keys]) {
      final d = DateTime.tryParse(k);
      if (d != null) days.add(dateOnly(d));
    }
    for (final a in activities) {
      days.add(dateOnly(a.date));
    }
    return days;
  }

  int stepsOn(DateTime d) {
    final k = dayKey(d);
    return (_sensorByDay[k] ?? 0) + (_manualByDay[k] ?? 0);
  }

  List<ActivityEntry> activitiesOn(DateTime d) =>
      activities.where((a) => isSameDay(a.date, d)).toList();

  int minutesOn(DateTime d) =>
      activitiesOn(d).fold(0, (sum, a) => sum + a.minutes);

  double distanceKmOn(DateTime d) {
    final fromSteps = Calc.distanceKm(stepsOn(d), profile.heightCm);
    final fromActivities = activitiesOn(d)
        .where((a) => !a.type.stepBased)
        .fold<double>(0, (sum, a) => sum + a.distanceKm);
    return fromSteps + fromActivities;
  }

  double caloriesOn(DateTime d) {
    final fromSteps = Calc.stepCalories(stepsOn(d), profile.weightKg);
    final fromActivities = activitiesOn(d)
        .where((a) => !a.type.stepBased)
        .fold<double>(0, (sum, a) => sum + a.calories);
    return fromSteps + fromActivities;
  }

  DaySummary summaryOn(DateTime d) => DaySummary(
        date: d,
        steps: stepsOn(d),
        minutes: minutesOn(d),
        calories: caloriesOn(d),
        distanceKm: distanceKmOn(d),
      );

  List<DaySummary> lastDays(int n) {
    final today = dateOnly(DateTime.now());
    return [
      for (var i = n - 1; i >= 0; i--) summaryOn(daysBefore(today, i)),
    ];
  }

  Map<ActivityType, int> minutesByTypeOn(DateTime d) {
    final map = <ActivityType, int>{};
    for (final a in activitiesOn(d)) {
      map[a.type] = (map[a.type] ?? 0) + a.minutes;
    }
    return map;
  }

  int get streak {
    final goal = profile.stepGoal;
    if (goal <= 0) return 0;
    var day = dateOnly(DateTime.now());
    if (stepsOn(day) < goal) day = daysBefore(day, 1);
    var count = 0;
    while (stepsOn(day) >= goal) {
      count++;
      day = daysBefore(day, 1);
    }
    return count;
  }

  AllTimeStats get allTime {
    final days = _allDays();
    var totalSteps = 0;
    var bestDay = 0;
    var distance = 0.0;
    var calories = 0.0;
    final goal = profile.stepGoal;
    final goalDays = <DateTime>[];

    for (final d in days) {
      final s = stepsOn(d);
      totalSteps += s;
      if (s > bestDay) bestDay = s;
      distance += distanceKmOn(d);
      calories += caloriesOn(d);
      if (goal > 0 && s >= goal) goalDays.add(d);
    }

    goalDays.sort();
    var longest = 0;
    var run = 0;
    DateTime? prev;
    for (final d in goalDays) {
      run = (prev != null && daysBefore(d, 1) == prev) ? run + 1 : 1;
      if (run > longest) longest = run;
      prev = d;
    }

    var bestWater = 0;
    for (final v in _waterByDay.values) {
      if (v > bestWater) bestWater = v;
    }

    return AllTimeStats(
      totalSteps: totalSteps,
      bestDaySteps: bestDay,
      totalDistanceKm: distance,
      totalCalories: calories,
      totalMinutes: activities.fold(0, (sum, a) => sum + a.minutes),
      longestStreak: longest,
      activityCount: activities.length,
      activityTypes: activities.map((a) => a.type).toSet().length,
      bestWaterGlasses: bestWater,
    );
  }
}
