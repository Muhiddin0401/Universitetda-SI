import 'activity_type.dart';

enum ActivitySource { manual, gps }

class ActivityEntry {
  const ActivityEntry({
    required this.id,
    required this.type,
    required this.minutes,
    required this.calories,
    required this.date,
    this.distanceKm = 0,
    this.note = '',
    this.source = ActivitySource.manual,
  });

  final String id;
  final ActivityType type;
  final int minutes;
  final double calories;
  final double distanceKm;
  final DateTime date;
  final String note;
  final ActivitySource source;

  Map<String, Object?> toMap(String userId) => {
        'id': id,
        'user_id': userId,
        'type': type.name,
        'minutes': minutes,
        'calories': calories,
        'distance_km': distanceKm,
        'date': date.toIso8601String(),
        'note': note,
        'source': source.name,
      };

  factory ActivityEntry.fromMap(Map<String, Object?> m) {
    return ActivityEntry(
      id: m['id'] as String,
      type: ActivityType.values.firstWhere(
        (t) => t.name == m['type'],
        orElse: () => ActivityType.other,
      ),
      minutes: (m['minutes'] as num).toInt(),
      calories: (m['calories'] as num).toDouble(),
      distanceKm: (m['distance_km'] as num?)?.toDouble() ?? 0,
      date: DateTime.parse(m['date'] as String),
      note: (m['note'] as String?) ?? '',
      source: ActivitySource.values.firstWhere(
        (s) => s.name == m['source'],
        orElse: () => ActivitySource.manual,
      ),
    );
  }
}
