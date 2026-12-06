class Reminder {
  const Reminder({
    required this.id,
    required this.enabled,
    required this.hour,
    required this.minute,
  });

  final String id;
  final bool enabled;
  final int hour;
  final int minute;

  static const String reminderWorkout = 'workout';
  static const String reminderSteps = 'steps';

  int get notificationId => id == reminderWorkout ? 1001 : 1002;

  static List<Reminder> defaults() => const [
        Reminder(id: reminderWorkout, enabled: false, hour: 18, minute: 0),
        Reminder(id: reminderSteps, enabled: false, hour: 20, minute: 0),
      ];

  Reminder copyWith({bool? enabled, int? hour, int? minute}) => Reminder(
        id: id,
        enabled: enabled ?? this.enabled,
        hour: hour ?? this.hour,
        minute: minute ?? this.minute,
      );

  Map<String, Object?> toMap(String userId) => {
        'user_id': userId,
        'reminder_id': id,
        'enabled': enabled ? 1 : 0,
        'hour': hour,
        'minute': minute,
      };

  factory Reminder.fromMap(Map<String, Object?> m) => Reminder(
        id: m['reminder_id'] as String,
        enabled: ((m['enabled'] as num?)?.toInt() ?? 0) == 1,
        hour: (m['hour'] as num).toInt(),
        minute: (m['minute'] as num).toInt(),
      );
}
