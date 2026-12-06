class UserProfile {
  const UserProfile({
    required this.name,
    required this.weightKg,
    required this.heightCm,
    required this.stepGoal,
    required this.minutesGoal,
    required this.calorieGoal,
    required this.distanceGoalKm,
    this.completed = false,
  });

  final String name;
  final double weightKg;
  final double heightCm;

  final int stepGoal;
  final int minutesGoal;
  final int calorieGoal;
  final double distanceGoalKm;

  final bool completed;

  factory UserProfile.defaults() => const UserProfile(
        name: '',
        weightKg: 70,
        heightCm: 170,
        stepGoal: 10000,
        minutesGoal: 30,
        calorieGoal: 400,
        distanceGoalKm: 5,
      );

  UserProfile copyWith({
    String? name,
    double? weightKg,
    double? heightCm,
    int? stepGoal,
    int? minutesGoal,
    int? calorieGoal,
    double? distanceGoalKm,
    bool? completed,
  }) {
    return UserProfile(
      name: name ?? this.name,
      weightKg: weightKg ?? this.weightKg,
      heightCm: heightCm ?? this.heightCm,
      stepGoal: stepGoal ?? this.stepGoal,
      minutesGoal: minutesGoal ?? this.minutesGoal,
      calorieGoal: calorieGoal ?? this.calorieGoal,
      distanceGoalKm: distanceGoalKm ?? this.distanceGoalKm,
      completed: completed ?? this.completed,
    );
  }

  Map<String, Object?> toMap(String userId) => {
        'user_id': userId,
        'name': name,
        'weight_kg': weightKg,
        'height_cm': heightCm,
        'step_goal': stepGoal,
        'minutes_goal': minutesGoal,
        'calorie_goal': calorieGoal,
        'distance_goal_km': distanceGoalKm,
        'completed': completed ? 1 : 0,
      };

  factory UserProfile.fromMap(Map<String, Object?> m) {
    final d = UserProfile.defaults();
    return UserProfile(
      name: (m['name'] as String?) ?? d.name,
      weightKg: (m['weight_kg'] as num?)?.toDouble() ?? d.weightKg,
      heightCm: (m['height_cm'] as num?)?.toDouble() ?? d.heightCm,
      stepGoal: (m['step_goal'] as num?)?.toInt() ?? d.stepGoal,
      minutesGoal: (m['minutes_goal'] as num?)?.toInt() ?? d.minutesGoal,
      calorieGoal: (m['calorie_goal'] as num?)?.toInt() ?? d.calorieGoal,
      distanceGoalKm:
          (m['distance_goal_km'] as num?)?.toDouble() ?? d.distanceGoalKm,
      completed: ((m['completed'] as num?)?.toInt() ?? 0) == 1,
    );
  }
}
