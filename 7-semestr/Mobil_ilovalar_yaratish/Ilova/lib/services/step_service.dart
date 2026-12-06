import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/foundation.dart';
import 'package:pedometer/pedometer.dart';
import 'package:permission_handler/permission_handler.dart';
import 'package:sensors_plus/sensors_plus.dart';

enum StepSource { none, pedometer, accelerometer }

class StepService {
  StreamSubscription<StepCount>? _pedometerSub;
  StreamSubscription<AccelerometerEvent>? _accelSub;

  Future<PermissionStatus> requestPermission() async {
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return Permission.activityRecognition.request();
      case TargetPlatform.iOS:
        return Permission.sensors.request();
      default:
        return PermissionStatus.denied;
    }
  }

  void startPedometer({
    required void Function(int steps) onSteps,
    required void Function(Object error) onError,
  }) {
    _pedometerSub?.cancel();
    _pedometerSub = Pedometer.stepCountStream.listen(
      (event) => onSteps(event.steps),
      onError: onError,
      cancelOnError: false,
    );
  }

  void stopPedometer() {
    _pedometerSub?.cancel();
    _pedometerSub = null;
  }

  void startAccelerometer({required void Function() onStep}) {
    _accelSub?.cancel();

    var above = false;
    var lastStepAt = DateTime.fromMillisecondsSinceEpoch(0);

    _accelSub = accelerometerEventStream(
      samplingPeriod: SensorInterval.gameInterval,
    ).listen(
      (e) {

        final magnitude = math.sqrt(e.x * e.x + e.y * e.y + e.z * e.z);
        if (!above && magnitude > 11.5) {
          above = true;
          final now = DateTime.now();

          if (now.difference(lastStepAt).inMilliseconds >= 300) {
            lastStepAt = now;
            onStep();
          }
        } else if (above && magnitude < 10.5) {
          above = false;
        }
      },
      onError: (_) {},
      cancelOnError: false,
    );
  }

  void stopAccelerometer() {
    _accelSub?.cancel();
    _accelSub = null;
  }

  void stopAll() {
    stopPedometer();
    stopAccelerometer();
  }
}
