import 'dart:convert';
import 'dart:math';

import 'package:crypto/crypto.dart';

import '../models/auth_account.dart';

class AuthService {
  AuthService._();

  static const _iterations = 10000;

  static String normalizeLogin(String s) => s.trim().toLowerCase();

  static String newId() => DateTime.now().microsecondsSinceEpoch.toString();

  static String newSalt() {
    final rnd = Random.secure();
    return base64Url.encode(List<int>.generate(16, (_) => rnd.nextInt(256)));
  }

  static String hashPassword(String password, String salt) {
    final saltBytes = utf8.encode(salt);
    List<int> digest =
        sha256.convert([...saltBytes, ...utf8.encode(password)]).bytes;
    for (var i = 0; i < _iterations; i++) {
      digest = sha256.convert([...digest, ...saltBytes]).bytes;
    }
    return base64Url.encode(digest);
  }

  static bool verify(String password, AuthAccount account) {
    final h = hashPassword(password, account.salt);
    if (h.length != account.hash.length) return false;
    var diff = 0;
    for (var i = 0; i < h.length; i++) {
      diff |= h.codeUnitAt(i) ^ account.hash.codeUnitAt(i);
    }
    return diff == 0;
  }
}
