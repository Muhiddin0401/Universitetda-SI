import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:geolocator/geolocator.dart' hide ActivityType;

import '../models/activity_type.dart';

enum GpsStatus { idle, running, paused }

enum GpsAccess { granted, serviceDisabled, denied, deniedForever }

class GpsResult {
  const GpsResult({required this.distanceKm, required this.duration});

  final double distanceKm;
  final Duration duration;
}

class GpsTracker extends ChangeNotifier {
  GpsStatus status = GpsStatus.idle;
  ActivityType type = ActivityType.walking;
  double distanceM = 0;
  GpsAccess? lastAccess;
  int fixCount = 0;

  final Stopwatch _stopwatch = Stopwatch();
  StreamSubscription<Position>? _sub;
  Timer? _ticker;
  Position? _last;
  bool _disposed = false;

  Duration get elapsed => _stopwatch.elapsed;

  double get distanceKm => distanceM / 1000;

  double get avgSpeedKmh {
    final hours = elapsed.inMilliseconds / 3600000;
    if (hours <= 0) return 0;
    return distanceKm / hours;
  }

  double get paceMinPerKm {
    if (distanceKm < 0.01) return 0;
    return elapsed.inMilliseconds / 60000 / distanceKm;
  }

  void setType(ActivityType t) {
    if (status != GpsStatus.idle) return;
    type = t;
    _notify();
  }

  Future<GpsAccess> checkAccess({bool request = true}) async {
    if (!await Geolocator.isLocationServiceEnabled()) {
      return GpsAccess.serviceDisabled;
    }
    var perm = await Geolocator.checkPermission();
    if (perm == LocationPermission.denied && request) {
      perm = await Geolocator.requestPermission();
    }
    if (perm == LocationPermission.denied) return GpsAccess.denied;
    if (perm == LocationPermission.deniedForever) {
      return GpsAccess.deniedForever;
    }
    return GpsAccess.granted;
  }

  Future<void> openLocationSettings() => Geolocator.openLocationSettings();
  Future<void> openAppSettings() => Geolocator.openAppSettings();

  Future<GpsAccess> start(ActivityType activity) async {
    final access = await checkAccess();
    lastAccess = access;
    if (access != GpsAccess.granted) {
      _notify();
      return access;
    }
    type = activity;
    distanceM = 0;
    fixCount = 0;
    _last = null;
    _stopwatch
      ..reset()
      ..start();
    status = GpsStatus.running;
    _listen();
    _startTicker();
    _notify();
    return access;
  }

  void pause() {
    if (status != GpsStatus.running) return;
    _sub?.cancel();
    _sub = null;
    _last = null;
    _stopwatch.stop();
    status = GpsStatus.paused;
    _notify();
  }

  void resume() {
    if (status != GpsStatus.paused) return;
    _stopwatch.start();
    status = GpsStatus.running;
    _listen();
    _notify();
  }

  GpsResult stop() {
    final result = GpsResult(distanceKm: distanceKm, duration: elapsed);
    _sub?.cancel();
    _sub = null;
    _ticker?.cancel();
    _ticker = null;
    _stopwatch
      ..stop()
      ..reset();
    _last = null;
    distanceM = 0;
    fixCount = 0;
    status = GpsStatus.idle;
    _notify();
    return result;
  }

  void _listen() {
    _sub?.cancel();
    _sub = Geolocator.getPositionStream(
      locationSettings: const LocationSettings(
        accuracy: LocationAccuracy.high,
        distanceFilter: 5,
      ),
    ).listen(
      _onPosition,
      onError: (_) {

      },
      cancelOnError: false,
    );
  }

  void _onPosition(Position p) {

    if (p.accuracy > 30) return;
    fixCount++;
    final last = _last;
    _last = p;
    if (last == null) {
      _notify();
      return;
    }
    final d = Geolocator.distanceBetween(
      last.latitude,
      last.longitude,
      p.latitude,
      p.longitude,
    );

    if (d >= 2 && d < 200) distanceM += d;
    _notify();
  }

  void _startTicker() {
    _ticker?.cancel();
    _ticker = Timer.periodic(const Duration(seconds: 1), (_) {
      if (status == GpsStatus.running) _notify();
    });
  }

  void _notify() {
    if (!_disposed) notifyListeners();
  }

  @override
  void dispose() {
    _disposed = true;
    _sub?.cancel();
    _ticker?.cancel();
    super.dispose();
  }
}
